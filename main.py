import hashlib
import hmac
import os
import secrets
import smtplib
import json
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path
from typing import Optional
from urllib.parse import quote

from fastapi import Depends, FastAPI, Form, HTTPException, Query, Request, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from itsdangerous import BadSignature, TimestampSigner
from sqlalchemy import or_
from sqlalchemy.orm import Session
from dotenv import load_dotenv

load_dotenv()

from database import Base, SessionLocal, engine
from inventory_seed import ensure_starter_inventory
from models import Admin, Brand, Enquiry, Setting, Vehicle

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", str(BASE_DIR / "static" / "uploads")))
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Car Dealership")
app.mount("/static/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

SECRET_KEY = os.getenv("SESSION_SECRET", "change-this-session-secret-in-production")
signer = TimestampSigner(SECRET_KEY)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def setting(db: Session, key: str, default: str = "") -> str:
    row = db.query(Setting).filter(Setting.key == key).first()
    return row.value if row and row.value is not None else default


def parse_phone_numbers(value: str) -> list:
    separators = value.replace(",", "\n").replace(";", "\n").replace("|", "\n")
    return [number.strip() for number in separators.splitlines() if number.strip()]


def vehicle_highlights(vehicle: Vehicle) -> list:
    specs = vehicle.specifications or {}
    highlights = []

    if specs.get("BEV CLTC ranges"):
        ranges = [f"BEV: {specs['BEV CLTC ranges']}"]
        if specs.get("EREV manufacturer CLTC electric ranges"):
            ranges.append(f"EREV electric: {specs['EREV manufacturer CLTC electric ranges']}")
        if specs.get("EREV combined CLTC range"):
            ranges.append(f"EREV combined: {specs['EREV combined CLTC range']}")
        highlights.append(("Range (CLTC)", "; ".join(ranges)))
    elif specs.get("Electric range by battery (WLTC)"):
        electric_range = specs["Electric range by battery (WLTC)"]
        combined_range = specs.get("Claimed combined range / acceleration")
        if combined_range:
            claimed_range = combined_range.split(" / ", 1)[0]
            electric_range += (
                f"; combined (claimed; configuration-dependent): {claimed_range}"
            )
        highlights.append(("Electric range (WLTC)", electric_range))
    elif specs.get("Manufacturer CLTC electric range"):
        highlights.append(
            ("Electric range (CLTC)", str(specs["Manufacturer CLTC electric range"]))
        )
    elif specs.get("CLTC range"):
        highlights.append(("Range (CLTC)", str(specs["CLTC range"])))
    else:
        for key, value in specs.items():
            if "range" in key.lower() and value and "note" not in key.lower():
                highlights.append((key, str(value)))
                break

    battery = next(
        (
            str(specs[key])
            for key in ("Battery chemistry / capacity", "Battery", "Battery options")
            if specs.get(key)
        ),
        None,
    )
    if battery:
        highlights.append(("Battery", battery))

    output = next(
        (
            str(specs[key])
            for key in (
                "Peak motor power / torque",
                "Rear motor power / torque",
                "Peak motor power",
                "Electric motor options",
                "Petrol engine",
            )
            if specs.get(key)
        ),
        None,
    )
    if output:
        if specs.get("Peak motor power") and specs.get("Peak torque"):
            output = f"{output} / {specs['Peak torque']}"
        highlights.append(("Motor / engine", output))

    drive = next(
        (
            str(specs[key])
            for key in (
                "Drive",
                "Motor / drive",
                "Powertrain / drive",
                "Available powertrains",
                "Powertrain",
            )
            if specs.get(key)
        ),
        None,
    )
    if drive:
        highlights.append(("Drive / powertrain", drive))

    seating = next(
        (
            str(specs[key])
            for key in ("Seating", "Seating / layout")
            if specs.get(key)
        ),
        None,
    )
    if seating:
        highlights.append(("Seats", seating))

    return highlights


def vehicle_comparison_rows(vehicles: list[Vehicle]) -> list:
    rows = [
        ("Year", [str(vehicle.year) if vehicle.year else "Not specified" for vehicle in vehicles]),
        ("Category", [vehicle.category or "Not specified" for vehicle in vehicles]),
        ("Powertrain", [vehicle.powertrain or "Not specified" for vehicle in vehicles]),
        ("Availability", [vehicle.availability.replace("_", " ").title() for vehicle in vehicles]),
        (
            "Price",
            [
                f"{vehicle.currency or 'GHS'} {vehicle.price:,.0f}"
                if vehicle.price
                else "Contact for Price"
                for vehicle in vehicles
            ],
        ),
    ]

    highlights = [dict(vehicle_highlights(vehicle)) for vehicle in vehicles]
    range_keys = ("Range (CLTC)", "Electric range (WLTC)", "Electric range (CLTC)")
    range_values = []
    for vehicle_highlights_map in highlights:
        range_values.append(
            next(
                (
                    vehicle_highlights_map[key]
                    for key in range_keys
                    if vehicle_highlights_map.get(key)
                ),
                "—",
            )
        )
    if any(value != "—" for value in range_values):
        rows.append(("Range", range_values))

    for label in ("Battery", "Motor / engine", "Drive / powertrain", "Seats"):
        values = [vehicle_highlights_map.get(label, "—") for vehicle_highlights_map in highlights]
        if any(value != "—" for value in values):
            rows.append((label, values))

    for key in (
        "Acceleration / maximum speed",
        "Combined system output",
        "Fuel consumption",
        "Dimensions (L x W x H)",
        "Wheelbase",
        "Fuel tank",
    ):
        values = [vehicle.specifications.get(key, "—") if vehicle.specifications else "—" for vehicle in vehicles]
        if any(value != "—" for value in values):
            rows.append((key, values))

    return rows


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 120000).hex()
    return f"pbkdf2_sha256${salt}${digest}"


def verify_password(password: str, password_hash: str) -> bool:
    try:
        algorithm, salt, digest = password_hash.split("$", 2)
        if algorithm != "pbkdf2_sha256":
            return False
        candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 120000).hex()
        return hmac.compare_digest(candidate, digest)
    except (ValueError, AttributeError):
        return False


def ensure_admin(db: Session):
    if db.query(Admin).count() == 0:
        username = os.getenv("ADMIN_USERNAME", "admin")
        password = os.getenv("ADMIN_PASSWORD", "ChangeMe123!")
        db.add(Admin(username=username, password_hash=hash_password(password)))
        db.commit()


def ensure_settings(db: Session):
    defaults = {
        "company_name": "990 OBEMOND AUTOS",
        "company_tagline": "DRIVE - BUY - SERVICE - TRUST",
        "company_description": "A modern Ghana-focused vehicle showroom. Official brand and model information is published only after confirmation.",
        "company_email": os.getenv("DEALERSHIP_EMAIL", ""),
        "phone": "+233 24 407 1803\n+233 27 955 4840\n+233 55 827 7149",
        "whatsapp": "",
        "address": "Mallam Top Bread, Accra, Ghana",
        "opening_hours": "Mon-Sat: 8:30 AM-6:00 PM",
        "currency": "GHS",
        "maps_url": "",
    }
    for key, value in defaults.items():
        if db.query(Setting).filter(Setting.key == key).first() is None:
            db.add(Setting(key=key, value=value))
    db.commit()


@app.on_event("startup")
def startup():
    db = SessionLocal()
    ensure_admin(db)
    ensure_settings(db)
    ensure_starter_inventory(db)
    db.close()


def public_context(db: Session, request: Request) -> dict:
    phone = setting(db, "phone")
    return {
        "request": request,
        "company_name": setting(db, "company_name", "990 OBEMOND AUTOS"),
        "company_tagline": setting(db, "company_tagline"),
        "company_description": setting(db, "company_description"),
        "company_email": setting(db, "company_email"),
        "phone": phone,
        "phone_numbers": parse_phone_numbers(phone),
        "whatsapp": setting(db, "whatsapp"),
        "address": setting(db, "address"),
        "opening_hours": setting(db, "opening_hours"),
        "currency": setting(db, "currency", "GHS"),
        "maps_url": setting(db, "maps_url"),
        "brands": db.query(Brand).order_by(Brand.name).all(),
        "vehicle_highlights": vehicle_highlights,
    }


def current_admin(request: Request, db: Session = Depends(get_db)):
    token = request.cookies.get("admin_session")
    if not token:
        raise HTTPException(status_code=401)
    try:
        username = signer.unsign(token.encode(), max_age=60 * 60 * 8).decode()
        if db.query(Admin).filter(Admin.username == username).first() is None:
            raise HTTPException(status_code=401)
        return True
    except (BadSignature, UnicodeDecodeError):
        raise HTTPException(status_code=401)


def send_email(db: Session, subject: str, body: str) -> bool:
    recipient = setting(db, "company_email")
    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    username = os.getenv("SMTP_USERNAME")
    password = os.getenv("SMTP_PASSWORD")
    if not recipient or not host or not username or not password:
        return False
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = os.getenv("SMTP_FROM", username)
    message["To"] = recipient
    message.set_content(body)
    with smtplib.SMTP(host, port, timeout=15) as smtp:
        smtp.starttls()
        smtp.login(username, password)
        smtp.send_message(message)
    return True


def reference(prefix: str) -> str:
    return f"{prefix}-{datetime.utcnow().strftime('%Y%m%d')}-{secrets.token_hex(4).upper()}"


@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    featured = db.query(Vehicle).filter(Vehicle.featured == True).order_by(Vehicle.created_at.desc()).limit(8).all()
    if not featured:
        featured = db.query(Vehicle).order_by(Vehicle.created_at.desc()).limit(8).all()
    ctx = public_context(db, request)
    ctx["featured"] = featured
    return templates.TemplateResponse("index.html", ctx)


@app.get("/vehicles", response_class=HTMLResponse)
def vehicles(
    request: Request,
    brand: Optional[str] = None,
    powertrain: Optional[str] = None,
    category: Optional[str] = None,
    availability: Optional[str] = None,
    q: Optional[str] = None,
    db: Session = Depends(get_db),
):
    query = db.query(Vehicle)
    if brand:
        query = query.filter(Vehicle.brand == brand)
    if powertrain:
        query = query.filter(Vehicle.powertrain == powertrain)
    if category:
        query = query.filter(Vehicle.category == category)
    if availability:
        query = query.filter(Vehicle.availability == availability)
    if q:
        pattern = f"%{q}%"
        query = query.filter(or_(Vehicle.brand.ilike(pattern), Vehicle.model.ilike(pattern), Vehicle.trim.ilike(pattern)))
    items = query.order_by(Vehicle.featured.desc(), Vehicle.created_at.desc()).all()
    ctx = public_context(db, request)
    ctx.update({"vehicles": items, "selected": {"brand": brand, "powertrain": powertrain, "category": category, "availability": availability, "q": q}})
    return templates.TemplateResponse("vehicles.html", ctx)


@app.get("/compare", response_class=HTMLResponse)
def compare(
    request: Request,
    ids: list[int] = Query(default=[]),
    db: Session = Depends(get_db),
):
    all_vehicles = db.query(Vehicle).order_by(
        Vehicle.featured.desc(), Vehicle.created_at.desc()
    ).all()
    selected_ids = list(dict.fromkeys(ids))[:3]
    selected_vehicles = []
    for vehicle_id in selected_ids:
        vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
        if vehicle:
            selected_vehicles.append(vehicle)

    ctx = public_context(db, request)
    ctx.update(
        {
            "vehicles": all_vehicles,
            "selected_vehicles": selected_vehicles,
            "selected_ids": [vehicle.id for vehicle in selected_vehicles],
            "comparison_rows": vehicle_comparison_rows(selected_vehicles)
            if len(selected_vehicles) >= 2
            else [],
        }
    )
    return templates.TemplateResponse("compare.html", ctx)


@app.get("/vehicles/{vehicle_id}", response_class=HTMLResponse)
def vehicle_detail(vehicle_id: int, request: Request, db: Session = Depends(get_db)):
    vehicle = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    similar = db.query(Vehicle).filter(Vehicle.id != vehicle.id).filter(
        or_(Vehicle.brand == vehicle.brand, Vehicle.category == vehicle.category)
    ).limit(3).all()
    ctx = public_context(db, request)
    ctx.update({"vehicle": vehicle, "similar": similar})
    return templates.TemplateResponse("vehicle_detail.html", ctx)


@app.post("/api/enquiries")
async def submit_enquiry(
    request: Request,
    db: Session = Depends(get_db),
    full_name: str = Form(...),
    phone: str = Form(...),
    email: Optional[str] = Form(None),
    whatsapp: Optional[str] = Form(None),
    country: Optional[str] = Form(None),
    city: Optional[str] = Form(None),
    brand: Optional[str] = Form(None),
    model: Optional[str] = Form(None),
    year: Optional[str] = Form(None),
    trim: Optional[str] = Form(None),
    quantity: Optional[int] = Form(1),
    preferred_contact: Optional[str] = Form(None),
    budget: Optional[str] = Form(None),
    colour: Optional[str] = Form(None),
    condition: Optional[str] = Form(None),
    message: Optional[str] = Form(None),
    enquiry_type: str = Form("enquiry"),
):
    if len(full_name.strip()) < 2 or len(phone.strip()) < 6:
        raise HTTPException(status_code=400, detail="Please provide a valid name and phone number.")
    ref = reference("RQ" if enquiry_type == "request" else "ENQ")
    row = Enquiry(
        reference=ref, enquiry_type=enquiry_type, full_name=full_name.strip(),
        phone=phone.strip(), email=email, whatsapp=whatsapp, country=country, city=city,
        brand=brand, model=model, year=year, trim=trim, quantity=quantity or 1,
        preferred_contact=preferred_contact, price_preference=budget, colour=colour,
        condition=condition, message=message,
    )
    db.add(row)
    db.commit()
    body = "\n".join([
        f"Reference: {ref}", f"Type: {enquiry_type}", f"Name: {full_name}",
        f"Phone: {phone}", f"Email: {email or 'Not provided'}", f"WhatsApp: {whatsapp or 'Not provided'}",
        f"Country: {country or 'Not provided'}", f"City: {city or 'Not provided'}",
        f"Brand: {brand or 'Not provided'}", f"Model: {model or 'Not provided'}",
        f"Year: {year or 'Not provided'}", f"Trim: {trim or 'Not provided'}",
        f"Quantity: {quantity or 1}", f"Colour: {colour or 'Not provided'}",
        f"Condition: {condition or 'Not provided'}", f"Budget: {budget or 'Not provided'}",
        f"Message: {message or 'Not provided'}",
    ])
    subject = f"NEW VEHICLE REQUEST - {full_name}" if enquiry_type == "request" else f"NEW {enquiry_type.upper()} - {full_name}"
    try:
        send_email(db, subject, body)
    except Exception:
        pass
    accept = request.headers.get("accept", "")
    if "application/json" in accept:
        return {"success": True, "reference": ref}
    return RedirectResponse(url=f"/thank-you?ref={quote(ref)}", status_code=303)


@app.get("/thank-you", response_class=HTMLResponse)
def thank_you(request: Request, ref: str = "", db: Session = Depends(get_db)):
    ctx = public_context(db, request)
    ctx["reference"] = ref
    return templates.TemplateResponse("thank_you.html", ctx)


@app.get("/about", response_class=HTMLResponse)
def about(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("about.html", public_context(db, request))


@app.get("/contact", response_class=HTMLResponse)
def contact(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse("contact.html", public_context(db, request))


@app.get("/request", response_class=HTMLResponse)
def request_vehicle(request: Request, db: Session = Depends(get_db)):
    ctx = public_context(db, request)
    ctx["brands"] = db.query(Brand).order_by(Brand.name).all()
    return templates.TemplateResponse("request.html", ctx)


@app.get("/admin/login", response_class=HTMLResponse)
def admin_login(request: Request, db: Session = Depends(get_db)):
    ctx = public_context(db, request)
    ctx["error"] = None
    return templates.TemplateResponse("admin/login.html", ctx)


@app.post("/admin/login")
def admin_login_submit(request: Request, username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.username == username).first()
    if not admin or not verify_password(password, admin.password_hash):
        ctx = public_context(db, request)
        ctx["error"] = "Invalid username or password."
        return templates.TemplateResponse("admin/login.html", ctx, status_code=401)
    response = RedirectResponse("/admin", status_code=303)
    response.set_cookie("admin_session", signer.sign(username).decode(), httponly=True, samesite="lax", max_age=60 * 60 * 8)
    return response


@app.post("/admin/logout")
def admin_logout():
    response = RedirectResponse("/admin/login", status_code=303)
    response.delete_cookie("admin_session")
    return response


@app.get("/admin", response_class=HTMLResponse)
def admin_dashboard(request: Request, db: Session = Depends(get_db), authorized=Depends(current_admin)):
    ctx = public_context(db, request)
    vehicles = db.query(Vehicle).order_by(Vehicle.created_at.desc()).all()
    enquiries = db.query(Enquiry).order_by(Enquiry.created_at.desc()).all()
    ctx.update({
        "vehicles": vehicles,
        "enquiries": enquiries,
        "vehicle_count": len(vehicles),
        "available_vehicle_count": sum(vehicle.availability == "available" for vehicle in vehicles),
        "enquiry_count": len(enquiries),
        "pending_enquiry_count": sum(enquiry.status == "pending" for enquiry in enquiries),
        "brands": db.query(Brand).order_by(Brand.name).all(),
    })
    return templates.TemplateResponse("admin/dashboard.html", ctx)


@app.post("/admin/vehicles")
async def admin_vehicle(
    request: Request,
    db: Session = Depends(get_db),
    authorized=Depends(current_admin),
    vehicle_id: Optional[int] = Form(None),
    brand: str = Form(...),
    model: str = Form(...),
    year: Optional[int] = Form(None),
    trim: Optional[str] = Form(None),
    category: Optional[str] = Form(None),
    powertrain: Optional[str] = Form(None),
    price: Optional[float] = Form(None),
    availability: str = Form("available"),
    featured: Optional[str] = Form(None),
    image: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    specifications: Optional[str] = Form("{}"),
):
    try:
        spec_data = json.loads(specifications or "{}")
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=400, detail="Specifications must be valid JSON.") from exc
    if not isinstance(spec_data, dict):
        raise HTTPException(status_code=400, detail="Specifications must be a JSON object.")
    if vehicle_id:
        row = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
        if not row:
            raise HTTPException(status_code=404)
    else:
        row = Vehicle()
        db.add(row)
    row.brand = brand
    row.model = model
    row.year = year
    row.trim = trim
    row.category = category
    row.powertrain = powertrain
    row.price = price
    row.currency = setting(db, "currency", "GHS")
    row.availability = availability
    row.featured = bool(featured)
    row.image = image
    row.description = description
    row.specifications = spec_data
    db.commit()
    if db.query(Brand).filter(Brand.name == brand).first() is None:
        db.add(Brand(name=brand))
        db.commit()
    return RedirectResponse("/admin", status_code=303)


@app.post("/admin/vehicles/{vehicle_id}/delete")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db), authorized=Depends(current_admin)):
    row = db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()
    if row:
        db.delete(row)
        db.commit()
    return RedirectResponse("/admin", status_code=303)


@app.post("/admin/enquiries/{enquiry_id}/status")
def update_enquiry(enquiry_id: int, status: str = Form(...), db: Session = Depends(get_db), authorized=Depends(current_admin)):
    row = db.query(Enquiry).filter(Enquiry.id == enquiry_id).first()
    if not row:
        raise HTTPException(status_code=404)
    row.status = status
    db.commit()
    return RedirectResponse("/admin", status_code=303)


@app.post("/admin/settings")
def update_settings(
    db: Session = Depends(get_db),
    authorized=Depends(current_admin),
    company_name: str = Form(""),
    company_tagline: str = Form(""),
    company_description: str = Form(""),
    company_email: str = Form(""),
    phone: str = Form(""),
    whatsapp: str = Form(""),
    address: str = Form(""),
    opening_hours: str = Form(""),
    currency: str = Form("GHS"),
    maps_url: str = Form(""),
):
    values = locals()
    for key in ("company_name", "company_tagline", "company_description", "company_email", "phone", "whatsapp", "address", "opening_hours", "currency", "maps_url"):
        row = db.query(Setting).filter(Setting.key == key).first()
        if row:
            row.value = values[key]
    db.commit()
    return RedirectResponse("/admin", status_code=303)


@app.post("/admin/upload")
async def upload_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    authorized=Depends(current_admin),
):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Only image uploads are allowed.")
    ext = Path(file.filename or "image").suffix.lower() or ".jpg"
    if ext not in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
        raise HTTPException(status_code=400, detail="Unsupported image format.")
    name = f"{secrets.token_hex(12)}{ext}"
    destination = UPLOAD_DIR / name
    with destination.open("wb") as output:
        output.write(await file.read())
    return {"url": f"/static/uploads/{name}"}

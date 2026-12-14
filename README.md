# Dealership Website

A complete FastAPI, SQLite, Jinja, HTML/CSS/JavaScript dealership website.

## Run locally

1. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and replace placeholder values.
3. Start the server:
   ```powershell
   python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
   ```
4. Open `http://127.0.0.1:8000`.

## Administration

Open `/admin/login`. The default credentials come from `ADMIN_USERNAME` and `ADMIN_PASSWORD`.
The provided defaults are `admin` / `ChangeMe123!`; change them before deployment.

## Gmail / SMTP notifications

Set `DEALERSHIP_EMAIL`, `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, and `SMTP_FROM`.
For Gmail, use an App Password rather than the account password. Submissions are always saved to SQLite before notification is attempted.

## WhatsApp

Set the WhatsApp number in `/admin` website settings using international format, for example `233501234567`.

## Database

The default database is `dealership.db`. `DATABASE_URL` can point to another SQLAlchemy-supported database. For PostgreSQL, install `psycopg[binary]` and use a PostgreSQL URL.

On startup, the app adds the starter vehicle listings if they are not already present. The starter listings are marked Available except for the Nissan NX8, which is marked On Request; no prices are assumed. Listings include sourced vehicle photos when available, image credits, specification links, and market/trim notes. Existing listings are not overwritten. Phone numbers in Website Settings can be entered one per line.

The default showroom address is Mallam Top Bread, Accra, Ghana; staff can change it under Website Settings.

Vehicle detail galleries provide selectable front, side, and available interior photos. Source and license credits are shown when required by the image license; optional CC0 credits are hidden. Color-matched exterior views are used where verified photo sets are available. Interior photos are omitted when a model-matched, reusable image could not be verified; model-year or market differences are identified in the gallery captions. Inventory cards and detail summaries surface the sourced driving range, battery, motor/powertrain, and seating details alongside the complete specification table.

The public `/compare` page lets customers select up to three vehicles and review their powertrain, range, battery, motor, seating, dimensions, and other key specifications side by side.

## Deploy to Render

A `render.yaml` Blueprint configures the web service, a persistent disk for the SQLite database and admin uploads, and a generated session secret. Push the repository to GitHub, then create a Blueprint in Render from that repository. Enter a unique admin username and password when prompted, before the first deploy. Render persistent disks require a paid web service; check the current price in Render before creating the service.

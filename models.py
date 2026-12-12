from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, Float, Integer, JSON, String, Text
from database import Base


class Brand(Base):
    __tablename__ = "brands"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    logo = Column(String, nullable=True)
    description = Column(Text, nullable=True)


class Vehicle(Base):
    __tablename__ = "vehicles"
    id = Column(Integer, primary_key=True)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    year = Column(Integer, nullable=True)
    trim = Column(String, nullable=True)
    category = Column(String, nullable=True)
    powertrain = Column(String, nullable=True)
    price = Column(Float, nullable=True)
    currency = Column(String, default="GHS")
    availability = Column(String, default="available")
    featured = Column(Boolean, default=False)
    image = Column(String, nullable=True)
    images = Column(JSON, default=list)
    description = Column(Text, nullable=True)
    specifications = Column(JSON, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow)


class Enquiry(Base):
    __tablename__ = "enquiries"
    id = Column(Integer, primary_key=True)
    reference = Column(String, unique=True, nullable=False)
    enquiry_type = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    email = Column(String, nullable=True)
    whatsapp = Column(String, nullable=True)
    country = Column(String, nullable=True)
    city = Column(String, nullable=True)
    brand = Column(String, nullable=True)
    model = Column(String, nullable=True)
    year = Column(String, nullable=True)
    trim = Column(String, nullable=True)
    quantity = Column(Integer, default=1)
    preferred_contact = Column(String, nullable=True)
    price_preference = Column(String, nullable=True)
    colour = Column(String, nullable=True)
    condition = Column(String, nullable=True)
    message = Column(Text, nullable=True)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)


class Admin(Base):
    __tablename__ = "admins"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="admin")


class Setting(Base):
    __tablename__ = "settings"
    key = Column(String, primary_key=True)
    value = Column(Text, nullable=True)

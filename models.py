from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    recipes = relationship("Recipe", back_populates="owner")
    reviews = relationship("Review", back_populates="user")

    class Recipe(Base):
        __tablename__ = "recipes"

        id = Column(Integer, primary_key=True, index=True)
        title = Column(String(100), nullable=False)
        description = Column(Text, nullable=True)
        ingredients = Column(Text, nullable=False)
        instructions = Column(Text, nullable=False)
        created_at = Column(DateTime(timezone=True), server_default=func.now())
        updated_at = Column(DateTime(timezone=True), onupdate=func.now())
        owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

        owner = relationship("User", back_populates="recipes")
        reviews = relationship("Review", back_populates="recipe", cascade="all, delete")

    class Review(Base):
        __tablename__ = "reviews"

        id = Column(Integer, primary_key=True, index=True)
        rating = Column(Integer, nullable=False)
        comment = Column(Text, nullable=True)
        created_at = Column(DateTime(timezone=True), server_default=func.now())
        updated_at = Column(DateTime(timezone=True), onupdate=func.now())
        user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
        recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)

        user = relationship("User", back_populates="reviews")
        recipe = relationship("Recipe", back_populates="reviews")
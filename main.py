from fastapi import FastAPI
from database import engine, Base
from routers import users, recipe, reviews

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Recipe API",
    description="An API for managing recipes",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(recipe.router)
app.include_router(reviews.router)
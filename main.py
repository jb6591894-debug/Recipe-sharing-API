from fastapi import FastAPI
from database import engine, Base
from routers import recipe, users

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Recipe API", description="An API for managing recipes")
app.include_router(recipe.router, tags=["Recipes"])
app.include_router(users.router, tags=["users"])
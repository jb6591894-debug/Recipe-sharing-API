from fastapi import FastAPI
from database import engine, Base
from routers import recipe, Users

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Recipe API", description="An API for managing recipes")
app.include_router(recipe.router, tags=["Recipes"])
app.include_router(Users.router, tags=["Users"])
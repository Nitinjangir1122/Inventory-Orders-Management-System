from fastapi import FastAPI

from database import engine, Base
import models

from routers import products, orders


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI application
app = FastAPI(
    title="Inventory & Order Management API",
    description="Backend API for managing products, inventory and orders",
    version="1.0.0"
)


# Register routers
app.include_router(products.router)
app.include_router(orders.router)


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Inventory & Order Management API is running"
    }
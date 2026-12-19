
from fastapi import FastAPI, HTTPException
from pathlib import Path
import json

app = FastAPI(title="Customer Data API")

# Read customer JSON file
file_path = Path(__file__).parent / "customers.json"

with open(file_path, "r") as file:
    customers = json.load(file)


# Home API
@app.get("/")
def home():
    return {"message": "Customer API is running"}


# Get all customers
@app.get("/customers")
def get_customers():
    return customers


# Get customer by ID
@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):

    for customer in customers:
        if customer["customer_id"] == customer_id:
            return customer

    raise HTTPException(
        status_code=404,
        detail="Customer not found"
    )


# Get active customers
@app.get("/active-customers")
def get_active_customers():

    return [
        customer for customer in customers
        if customer["status"] == "Active"
    ]


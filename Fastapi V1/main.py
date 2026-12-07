from fastapi import FastAPI
from model import product
app = FastAPI()

@app.get("/greeting")

def greeting():
    return "Hello, welcome to FastAPI!"

products=[
    product(id=1, name="Product 1", description="Description 1", price=10.99, quantity=5),
    product(id=2, name="Product 2", description="Description 2", price=19.99, quantity=3),
    product(id=3, name="Product 3", description="Description 3", price=5.99, quantity=10),
    product(id=4, name="Product 4", description="Description 4", price=15.99, quantity=2),
    product(id=5, name="Product 5", description="Description 5", price=8.99, quantity=7)
]

@app.get("/list_products")

def get_all_products():
    return products
from fastapi import FastAPI
from model import product
app = FastAPI()

#greetings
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

#getting all products
@app.get("/list_products")

def get_all_products():
    return products


#getting product by id
@app.get("/product/{id}")
def get_product_by_id(id:int):
    for product in products:
        if product.id == id:
            return product
    return "Product not found"


#adding new product
@app.post("/add_new_product")

def add_new_product(new_product: product):
    products.append(new_product)
    return new_product


#Update the product
@app.put("/product/{id}")
def update_product(id:int, updated_product: product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = updated_product
            return "Product updated successfully"
    return "Product not found"


#Delete the product by id
@app.delete("/product/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            products.remove(products[i]) ## del products[i]
            return "product delete succefully"
    return "product not found"
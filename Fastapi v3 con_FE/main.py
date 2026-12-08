from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

##frontend connect CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
)
database_models.Base.metadata.create_all(bind=engine)
#greetings
@app.get("/greeting")

def greeting():
    return "Hello, welcome to FastAPI!"

products=[
    product(id=1, name="Product 1", description="Description 1", price=10.99, quantity=5),
    product(id=2, name="Product 2", description="Description 2", price=19.99, quantity=3),
    product(id=3, name="Product 3", description="Description 3", price=5.99, quantity=10),
    product(id=4, name="Product 4", description="Description 4", price=15.99, quantity=2),
    product(id=5, name="table table", description="Description 5", price=8.99, quantity=7)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()  


def init_db():
    db=session()
    count = db.query(database_models.Product).count()

    if count == 0:

        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        db.commit()

init_db()

#getting all products
@app.get("/products")

def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products


#getting product by id
@app.get("/products/{id}")
def get_product_by_id(id:int, db:Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if product:
        return product
    return "Product not found"


#adding new product
@app.post("/products")

def add_new_product(new_product: product, db:Session = Depends(get_db)):
    db.add(database_models.Product(**new_product.model_dump()))
    db.commit()
    return new_product


#Update the product
@app.put("/products/{id}")
def update_product(id:int, updated_product: product , db:Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if product:
        product.name = updated_product.name
        product.description = updated_product.description
        product.price = updated_product.price
        product.quantity = updated_product.quantity
        db.commit()
        return "Product updated successfully"
    else:
        return "Product not found"


#Delete the product by id
@app.delete("/products/{id}")
def delete_product(id: int, db:Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if product:
        db.delete(product)
        db.commit()
        return "Product deleted successfully"
    else:
        return "Product not found" 
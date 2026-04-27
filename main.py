from fastapi import Depends, FastAPI
from models import Product
from database import SessionLocal , engine
import database_model 
from sqlalchemy.orm import session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to Fast API"

products = [
    Product(id=1, name="Phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="Laptop", description="working", price=999, quantity=6),
    Product(id=3, name="Headphones", description="noise cancelling", price=199, quantity=15),
    Product(id=4, name="Smartwatch", description="fitness tracking", price=149, quantity=20)
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = SessionLocal()
    count = db.query(database_model.Product).count()
    if count == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()

# def init_db():
#     db = SessionLocal()
#     try:
#         # 1. Check if the product table has any data
#         # We look for the first record. If it's None, the table is empty.
#         if db.query(database_model.Product).first() is None:
#             print("Seeding database...")
#             for product in products:
#                 db.add(database_model.Product(**product.model_dump()))
#             db.commit()
#             print("Database initialized successfully!")
#         else:
#             print("Products already exist in database. Skipping init.")
#     except Exception as e:
#         print(f"Error during init: {e}")
#         db.rollback() # Undo any partial changes if it fails
#     finally:
#         db.close() # Always close the connection when done!

# Now you can keep this here safely
init_db()

@app.get("/products")
def get_all_products(db: SessionLocal = Depends(get_db)):
    # db = SessionLocal()
    db_products = db.query(database_model.Product).all()

    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int, db: SessionLocal = Depends(get_db) ):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
            return db_product
    return "product not found"

@app.post("/product")
def add_product(product: Product, db: SessionLocal = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product")
def update_product(id: int, product: Product,db: SessionLocal = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.quantity = product.quantity
        db_product.price = product.price
        db.commit()
        return "Product updated sucessfully"

    else:
        return "Product not found"

@app.delete('/product')
def del_product(id: int, db: SessionLocal = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return " Product deleted" 
    else:
        return "Product not found"
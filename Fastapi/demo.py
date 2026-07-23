"---python -m uvicorn demo:app --reload---"

from fastapi import FastAPI,Path
from pydantic import BaseModel
app=FastAPI()

products={
    1: {'name':"phone",'description':"Its a smartphone",'price':15000,'qty':1},
    2: {'name':"laptop",'description':"Its a laptop",'price':30000,'qty':2},
    3: {'name':"television",'description':"Its a TV",'price':50000,'qty':3}
}

class Product(BaseModel):
    name:str
    description:str
    price:int
    qty:int

class UpdateProduct(BaseModel):
    name:Optional[str]=None
    description:Optional[str]=None
    price:Optional[int]=None
    qty:Optional[int]=None
    
@app.get("/")
def demo():
    return " Welcome to fast api"

@app.get("/products/{product_id}")
def get_products(product_id:int = Path(description="ID of the product you want to view")):
        return products[product_id]

@app.get("/products")
def get_all_products():
    return products

@app.get("/get-by-name")
def get_by_name(name:str):
    for i in products:
        if products[i]['name']==name:
            return products[i]
    return ("Data Not Found")

@app.post("/create-product/{product_id}")
def create_product(product_id:int,product:Product):
        if product_id in products:
            return ("Product already exists")
        products[product_id]=product
        return  products[product_id]

@app.put("/update-product/{product_id}")
def update_product(product_id:int,product:UpdateProduct):
        if product_id not in products:
            return ("Product does not exist")
        if product.name!= None:
            products[product_id].name=product.name
        if product.description!= None:
            products[product_id].description=product.description
        if product.price!= None:
            products[product_id].price=product.price
        if product.qty!= None:
            products[product_id].qty=product.qty
        return  products[product_id]
        
@app.delete("/delete-product/{product_id}")
def delete_product(product_id:int):
        if product_id not in products:
            return ("Product does not exist")
        del products[product_id]
        return  ("Product deleted")

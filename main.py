# this is for routes handling and actuall intracting with db via sessions
from contextlib import asynccontextmanager
from fastapi import FastAPI,Depends
from sqlmodel import SQLModel,Session,select
from database import engine, get_session
from models.product import Product

@asynccontextmanager
async def lifespan(app:FastAPI):
    SQLModel.metadata.create_all(engine)
    yield
    # app shutdown 

app = FastAPI(lifespan=lifespan) 

#now creating routes using app instance

@app.get("/")
def root():
    return {"root" :" this is root "}

@app.post("/product")
def create_product( product :Product , session :Session = Depends(get_session)) -> Product:
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

@app.get("/getit/{id}")
def get_product(pro_id : int , session :Session = Depends(get_session)) -> Product :
    prod = session.get(Product,pro_id)
    return prod


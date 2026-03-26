from fastapi import FastAPI
from database_connection import engine
import models
from routers import customers, users , products#, purchase_orders, stores

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(customers.router)
#app.include_router(users.router)
app.include_router(products.router)
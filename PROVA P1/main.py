from fastapi import FastAPI
from routes.capcom_routes import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"Message": "Sistema de cadastro de Capcom com MongoDB e FastAPI"}
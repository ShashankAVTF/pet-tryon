from fastapi import FastAPI
from app.routes import upload, generate

app = FastAPI(title="Pet Try-On API")

app.include_router(upload.router)
app.include_router(generate.router)
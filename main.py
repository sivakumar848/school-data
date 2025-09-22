from fastapi import FastAPI
from routes.routes import app
siva=FastAPI()

siva.include_router(app)
import os
import sys
import requests
from fastapi import FastAPI

SECRET_KEY = os.environ.get("SECRET_KEY", "dev")
app = FastAPI()

@app.get("/")
def home():
    return {"message": "P3 FastAPI OK", "requests": requests.__version__}

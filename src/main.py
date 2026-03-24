from fastapi import FastAPI
from src.api.report import router

app = FastAPI(title="Users", version="1.0")
app.include_router(router)


from fastapi import FastAPI
from .routes import router
from .database import init_db

app = FastAPI(title="Community Forum")
app.include_router(router)

@app.on_event("startup")
def on_startup():
    init_db()

from fastapi import FastAPI
from routes.chat import router as chat_router
from db.db import init_db
from fastapi.middleware.cors import CORSMiddleware
from db.db import engine, Base
from routes.chat import router
import logging
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s:%(name)s:%(message)s"
)

logger = logging.getLogger("voice_bot")


app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(router)

init_db()
#app.include_router(chat_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "frontend"),
    name="static"
)

@app.get("/")
def serve_ui():
    return FileResponse("frontend/index.html")

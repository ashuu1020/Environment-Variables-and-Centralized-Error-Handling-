
import os
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "FastAPI Application")
DATABASE_URL = os.getenv("DATABASE_URL", "")

app = FastAPI(title=APP_NAME)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": "Something went wrong on the server"
        }
    )


@app.get("/config")
def show_config():
    return {
        "app_name": APP_NAME,
        "database_configured": bool(DATABASE_URL)
    }


@app.get("/error")
def make_error():
    raise RuntimeError("Demo error")

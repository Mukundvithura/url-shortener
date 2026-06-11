from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse, FileResponse
from database import engine
import models
from sqlalchemy.orm import Session
from database import SessionLocal
from routes.auth import router as auth_router
from routes.urls import router as urls_router
from services import get_original_url

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("templates/index.html")

app.include_router(auth_router)
app.include_router(urls_router)

@app.get("/{short_code}")
def redirect_url(short_code: str):
    db: Session = SessionLocal()

    try:
        url = get_original_url(db, short_code)

        if not url:
            raise HTTPException(
                status_code=404,
                detail="Short URL not found"
            )

        return RedirectResponse(
            url=url.original_url,
            status_code=307
        )

    finally:
        db.close()

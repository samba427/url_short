import secrets
import string

from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import models, schemas


Base.metadata.create_all(bind=engine)

app=FastAPI()

@app.get("/")
def home():
    return {"message": "URL shortener API is running!"}

@app.get("/about")
def about():
    return {"project": "URL Shortener"}

def generate_short_code(db: Session) -> str:
    characters = string.ascii_letters + string.digits

    while True:
        short_code = ''.join(
            secrets.choice(characters) for _ in range(6)
        )

        existing_url = db.query(models.URL).filter(
            models.URL.short_code == short_code
        ).first()

        if existing_url is None:
            return short_code

@app.post("/shorten", response_model=schemas.URLResponse) #major functional block
def shorten_url(url: schemas.URLCreate, db: Session = Depends(get_db)):
    short_code = generate_short_code(db)
    db_url = models.URL(
        short_code=short_code,
        original_url=str(url.original_url)
    )

    db.add(db_url)
    db.commit()
    db.refresh(db_url)

    return {
        "short_code": db_url.short_code,
        "short_url": f"http://localhost:8000/{db_url.short_code}",
        "original_url": db_url.original_url
    }

@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    db_url = db.query(models.URL).filter(
        models.URL.short_code == short_code
    ).first()

    if db_url is None:
        raise HTTPException(status_code=404, detail="URL not found")

    return RedirectResponse(url=str(db_url.original_url))

from fastapi import HTTPException
from models import URL
from utils import generate_short_code
from sqlalchemy.orm import Session


def create_short_url(db, original_url, user_id):
    
    while True:
        short_code = generate_short_code()

        existing_url = (
            db.query(URL)
            .filter(URL.short_code == short_code)
            .first()
        )

        if not existing_url:
            break
    url = URL(
        user_id=user_id,
        original_url=original_url,
        short_code=short_code
    )

    db.add(url)
    db.commit()
    db.refresh(url)

    return url


def get_original_url(db, short_code):
    
    url = (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )

    if not url:
        return None

    url.click_count += 1
    db.commit()
    return url
def get_user_urls(
    db: Session,
    user_id: int
):
    return (
        db.query(URL)
        .filter(URL.user_id == user_id)
        .all()
    )

def delete_url(
    db: Session,
    short_code: str,
    user_id: int
):
    url = (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )

    if not url or url.user_id != user_id:
        raise HTTPException(
            status_code=404,
            detail="URL not found"
        )

    db.delete(url)
    db.commit()

    return {
        "message": "URL deleted successfully"
    }

def get_url_stats(
    db: Session,
    short_code: str,
    user_id: int
):
    url = (
        db.query(URL)
        .filter(
            URL.short_code == short_code,
            URL.user_id == user_id
        )
        .first()
    )

    if not url:
        raise HTTPException(
            status_code=404,
            detail="URL not found"
        )

    return url
    
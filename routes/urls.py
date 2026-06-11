from fastapi import APIRouter, Header
from sqlalchemy.orm import Session
from database import SessionLocal
from schemas import URLCreate, URLResponse
from services import create_short_url,get_user_urls,delete_url,get_url_stats

from core.security import (
    decode_access_token
)

router = APIRouter(
    prefix="/urls",
    tags=["URLs"]
)


@router.post("/shorten", response_model=URLResponse)
def shorten(
    url: URLCreate,
    authorization: str = Header(...)
):
    db: Session = SessionLocal()

    try:
        token = authorization.replace(
            "Bearer ",
            ""
        )

        payload = decode_access_token(
            token
        )
        
        user_id = int(
            payload["sub"]
        )

        short_url = create_short_url(
            db=db,
            original_url=str(
                url.original_url
            ),
            user_id=user_id
        )

        return short_url

    finally:
        db.close()

@router.get("/my-urls", response_model=list[URLResponse])


def my_urls(
    authorization: str = Header(...)
):
    db: Session = SessionLocal()


    try:
        token = authorization.replace(
            "Bearer ",
            ""
        )

        payload = decode_access_token(
            token
        )

        user_id = int(
            payload["sub"]
        )

        urls = get_user_urls(
            db=db,
            user_id=user_id
        )

        return urls

    finally:
        db.close()
        
@router.delete("/{short_code}")
def delete_short_url(
    short_code: str,
    authorization: str = Header(...)
):
    db: Session = SessionLocal()

    try:
        token = authorization.replace(
            "Bearer ",
            ""
        )

        payload = decode_access_token(
            token
        )

        user_id = int(
            payload["sub"]
        )

        return delete_url(
            db=db,
            short_code=short_code,
            user_id=user_id
        )

    finally:
        db.close()
@router.get(
    "/{short_code}/stats",
    response_model=URLResponse
)
def url_stats(
    short_code: str,
    authorization: str = Header(...)
):
    db: Session = SessionLocal()

    try:
        token = authorization.replace(
            "Bearer ",
            ""
        )

        payload = decode_access_token(
            token
        )

        user_id = int(
            payload["sub"]
        )

        return get_url_stats(
            db=db,
            short_code=short_code,
            user_id=user_id
        )

    finally:
        db.close()
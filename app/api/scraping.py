# backend/app/api/scraping.py
from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel
from app.scraper.post_comments import scrape_linkedin_post_comments

router = APIRouter()

class PostInput(BaseModel):
    post_url: str

@router.post("/post")
def scrape_post(input_data: PostInput):
    try:
        # Scrape up to 10 candidate profile URLs from the post
        profiles = scrape_linkedin_post_comments(input_data.post_url, limit=10)
        return {"status": "success", "profiles": profiles}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

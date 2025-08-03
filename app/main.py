# backend/app/main.py
from fastapi import FastAPI
from app.api import scraping, scheduler, match

app = FastAPI(title="LinkedIn Candidate Screener")

app.include_router(scraping.router, prefix="/scrape")
app.include_router(scheduler.router, prefix="/schedule")
app.include_router(match.router, prefix="/match")

@app.get("/")
def root():
    return {"message": "LinkedIn Candidate Screener API running"}

from playwright.sync_api import sync_playwright
import time
from typing import List
import os

def scrape_linkedin_post_comments(post_url: str, limit: int = 10) -> List[str]:
    profile_urls = []

    session_path = os.path.join(os.path.dirname(__file__), "linkedin_session.json")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(storage_state=session_path)
        page = context.new_page()

        page.goto(post_url)
        page.wait_for_timeout(5000)

        for _ in range(5):
            page.mouse.wheel(0, 1000)
            time.sleep(1)

        comment_elements = page.query_selector_all("a.app-aware-link")
        for el in comment_elements:
            href = el.get_attribute("href")
            if href and "/in/" in href and href not in profile_urls:
                profile_urls.append(href)
            if len(profile_urls) >= limit:
                break

        browser.close()

    return profile_urls

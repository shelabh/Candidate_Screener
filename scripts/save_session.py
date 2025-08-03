# backend/scripts/save_session.py
from playwright.sync_api import sync_playwright
import os

def save_linkedin_session():
    session_path = "app/scraper/linkedin_session.json"
    os.makedirs(os.path.dirname(session_path), exist_ok=True)  # ✅ Ensure path exists

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("Please log in to LinkedIn manually...")
        page.goto("https://www.linkedin.com/login")
        page.wait_for_timeout(30000)  # 30 seconds to log in manually

        context.storage_state(path=session_path)
        print("✅ LinkedIn session saved!")

        browser.close()


if __name__ == "__main__":
    save_linkedin_session()

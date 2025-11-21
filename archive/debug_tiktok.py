from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        print("Navigating to TikTok...")
        page.goto("https://www.tiktok.com/@fireship_dev")
        
        print("Waiting for page to load...")
        time.sleep(5)
        
        title = page.title()
        print(f"Page Title: {title}")
        
        # Check if we see video elements
        videos = page.locator('div[data-e2e="user-post-item"]').count()
        print(f"Found {videos} video elements.")
        
        browser.close()

if __name__ == "__main__":
    run()

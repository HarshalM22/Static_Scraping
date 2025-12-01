import requests
from playwright.sync_api import sync_playwright
from config.settings import SETTINGS
from app.scraper_module.parser import parse_html_content, parse_api_content
import time

def fetch_static_or_api(url: str) -> dict:
    """Fetches non-dynamic content using simple requests."""
    try:
        response = requests.get(url, headers={'User-Agent': SETTINGS.USER_AGENT}, timeout=10)
        response.raise_for_status() # Raise exception for bad status codes
        
        content_type = response.headers.get('Content-Type', '').lower()

        if 'application/json' in content_type:
            return {'url': url, 'type': 'API', 'data': parse_api_content(response.text)}
        
        # Assume HTML for all others that aren't clearly JSON
        return {'url': url, 'type': 'STATIC_HTML', 'data': parse_html_content(response.text)}

    except requests.RequestException as e:
        return {'url': url, 'error': f"Request failed: {e}"}

def fetch_dynamic_page(url: str) -> dict:
    """Fetches dynamic content using Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=SETTINGS.HEADLESS_MODE)
        page = browser.new_page()
        
        try:
            # 1. Navigate and wait for content to load
            page.goto(url, wait_until="domcontentloaded", timeout=SETTINGS.DEFAULT_TIMEOUT_MS)
            
            # Optional: Simulate scrolling to load lazy content
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(2) # Give JS a moment to execute

            # 2. Get the final, rendered HTML content
            final_html = page.content()
            
            # 3. Use the parser to structure the data
            structured_data = parse_html_content(final_html)

            browser.close()
            return {'url': url, 'type': 'DYNAMIC_HTML', 'data': structured_data}
            
        except Exception as e:
            browser.close()
            return {'url': url, 'error': f"Playwright failed: {e}"}

def process_link(url: str) -> dict:
    """Determines the best method to scrape the link."""
    # Heuristic: Check if the link strongly suggests it's a dynamic page (e.g., a Single Page App structure)
    if any(keyword in url for keyword in ['app.', '#', '?']):
        print(f"Processing {url} as DYNAMIC...")
        return fetch_dynamic_page(url)
    else:
        print(f"Processing {url} as STATIC/API...")
        return fetch_static_or_api(url)
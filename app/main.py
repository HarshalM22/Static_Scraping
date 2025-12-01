from app.scraper_module.fetcher import process_link
from app.storage_module.mongodb_handler import DB_HANDLER
import time

# Example input list of links (in a real system, this would come from a queue or API)
INPUT_LINKS = [
    "https://en.wikipedia.org/wiki/Playwright_(software)",
    "https://api.github.com/users/playwright",
    "https://playwright.dev/docs/browsers" # Placeholder for a dynamic site
]

def run_system():
    """Main function to iterate through links and store data."""
    print("Starting data collection process...")
    
    for url in INPUT_LINKS:
        start_time = time.time()
        
        # 1. Fetch and Scrape
        raw_output = process_link(url)
        
        # 2. Prepare Data for DB
        db_document = {
            'input_url': url,
            'collection_timestamp': time.time(),
            'status': 'SUCCESS' if 'error' not in raw_output else 'FAILED',
            'raw_data_dump': raw_output
        }
        
        # 3. Store Data
        insert_id = DB_HANDLER.insert_data(db_document)
        
        end_time = time.time()
        print(f"Finished {url}. DB ID: {insert_id}. Time taken: {end_time - start_time:.2f}s\n")

if __name__ == "__main__":
    # Ensure Playwright dependencies are installed for the system
    # NOTE: Run 'playwright install' in your environment before running this script
    run_system()



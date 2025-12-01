import json
from bs4 import BeautifulSoup

def parse_html_content(html_content: str) -> dict:
    """Extracts structured and unstructured data from raw HTML."""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # 1. Surface-Level Text
    full_text = soup.body.get_text(separator=' ', strip=True) if soup.body else ""

    # 2. Metadata
    title = soup.title.string if soup.title else ""
    meta_description = soup.find('meta', attrs={'name': 'description'})
    description = meta_description.get('content') if meta_description else ""

    # 3. Image URLs
    image_urls = [
        img.get('src') for img in soup.find_all('img') if img.get('src')
    ]
    
    # 4. Simple Structured Extraction (e.g., links in main content)
    main_links = [
        a.get('href') for a in soup.find_all('a', limit=10) # Limit to 10 for example
    ]

    return {
        'title': title,
        'description': description,
        'full_text_content': full_text,
        'image_urls': image_urls,
        'surface_level_links': main_links,
    }

def parse_api_content(json_content: str) -> dict:
    """Parses raw JSON content from an API endpoint."""
    try:
        data = json.loads(json_content)
        return {"api_raw_data": data}
    except json.JSONDecodeError:
        return {"api_raw_data": "Invalid JSON"}
import requests
from bs4 import BeautifulSoup

def scrape_website(url: str) -> str:
    """Fetch website content and return as plain text."""
    try:
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        texts = soup.stripped_strings
        return "\n".join(texts)
    except Exception as e:
        return f"⚠️ Failed to fetch website: {e}"

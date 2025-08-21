# scraper/email_scraper.py
import re
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

ua = UserAgent()

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@yahoo\.[a-z]{2,}")

def scrape_emails(query, proxy=None):
    headers = {"User-Agent": ua.random}
    url = f"https://www.google.com/search?q={query}"
    try:
        response = requests.get(url, headers=headers, proxies=proxy, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        emails = set(EMAIL_REGEX.findall(soup.get_text()))
        return emails
    except Exception as e:
        print(f"[!] Error scraping {query}: {e}")
        return set()

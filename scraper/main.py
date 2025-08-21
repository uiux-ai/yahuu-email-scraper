# scraper/main.py
from scraper.proxy_handler import load_proxies
from scraper.dork_handler import load_dorks
from scraper.email_scraper import scrape_emails
import random

def main():
    proxies = load_proxies()
    dorks = load_dorks()

    if not dorks:
        print("[-] No dorks provided. Exiting.")
        return

    results = set()
    for dork in dorks:
        proxy = None
        if proxies:
            proxy_addr = random.choice(proxies)
            proxy = {"http": proxy_addr, "https": proxy_addr}
        emails = scrape_emails(dork, proxy)
        results.update(emails)

    print("\n[+] Found emails:")
    for email in results:
        print("  -", email)

if __name__ == "__main__":
    main()

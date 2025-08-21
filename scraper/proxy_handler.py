# scraper/proxy_handler.py
def load_proxies(proxy_file="proxies.txt"):
    proxies = []
    try:
        with open(proxy_file, "r") as f:
            proxies = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("[!] No proxies.txt found. Using direct connection.")
    return proxies

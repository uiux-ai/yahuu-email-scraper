# scraper/dork_handler.py
def load_dorks(dork_file="dorks.txt"):
    dorks = []
    try:
        with open(dork_file, "r") as f:
            dorks = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("[!] No dorks.txt found. Please create one.")
    return dorks

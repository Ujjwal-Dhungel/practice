import requests
from bs4 import BeautifulSoup
import os

# Create folder if it doesn't exist
os.makedirs("scraped_data", exist_ok=True)

page_count = 1

while True:
    url = f"https://quotes.toscrape.com/page/{page_count}/"

    res = requests.get(url, timeout=10)

    # Check HTTP response
    res.raise_for_status()

    soup = BeautifulSoup(res.text, "lxml")

    quotes = soup.select("div.quote")

    if not quotes:
        print("No valid pages anymore...")
        break

    with open(
        f"scraped_data/quotes{page_count}.html",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(res.text)

    print(f"Downloaded data from page {page_count}")

    page_count += 1
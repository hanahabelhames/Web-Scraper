import requests
from bs4 import BeautifulSoup
import json
import time

# URL to scrape
URL = "https://quotes.toscrape.com/page/{}/"

# File to save data
OUTPUT_FILE = "data.json"

def scrape_quotes():
    all_quotes = []

    for page in range(1, 6):  # scrape first 5 pages
        print(f"Scraping page {page}...")
        response = requests.get(URL.format(page))
        if response.status_code != 200:
            print(f"Failed to load page {page}")
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Find all quotes on the page
        quotes = soup.find_all("div", class_="quote")

        for quote in quotes:
            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in quote.find_all("a", class_="tag")]

            all_quotes.append({
                "text": text,
                "author": author,
                "tags": tags
            })

        time.sleep(1)  # be nice to the server (avoid overloading it)

    return all_quotes


def save_to_json(data):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"\n✅ Saved {len(data)} quotes to {OUTPUT_FILE}")


def main():
    print("Starting web scraping...")
    quotes = scrape_quotes()
    save_to_json(quotes)
    print("Done!")


if __name__ == "__main__":
    main()

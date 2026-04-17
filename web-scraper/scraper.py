import requests
from bs4 import BeautifulSoup
import csv
import time

base_url = "http://quotes.toscrape.com/page/{}/"

with open("quotes.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author", "Tags"])

    page = 1

    while True:
        url = base_url.format(page)
        print(f"Scraping page {page}...")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print("Request failed:", e)
            break

        response.encoding = response.apparent_encoding

        soup = BeautifulSoup(response.text, "html.parser")
        quotes = soup.find_all("div", class_="quote")

        if not quotes:
            break

        for quote in quotes:
            text = quote.find("span", class_="text").get_text(strip=True)
            author = quote.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in quote.find_all("a", class_="tag")]

            writer.writerow([text, author, ", ".join(tags)])

        page += 1
        time.sleep(1)

print("Done. Saved to quotes.csv")
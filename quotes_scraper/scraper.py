# import requests
# from bs4 import BeautifulSoup

# url = "https://quotes.toscrape.com/"
# try:
#     r = requests.get(url,timeout=10)
#     r.raise_for_status()
#     soup = BeautifulSoup(r.text,"html.parser")

#     quotes = soup.find_all("div", class_="quote")
#     print("Quotes in page:", len(quotes))

#     first = quotes[0]
#     print("Quote:",first.find("span",class_="text").text.strip())
#     print("Aurther:", first.find("small",class_="author").text.strip())
#     print("Tags:", first.find("div",class_="tags").find("meta", class_="keywords").get("content",""))

# except requests.exceptions.RequestException  as e:
#     print("Request Failed:",  e)

import os
import requests
from bs4 import BeautifulSoup
import csv
import json
import time

BASE_URL = "https://quotes.toscrape.com/page/{}/"

def fetch_page(url):
    try:
        r = requests.get(url,timeout=10)
        r.raise_for_status()
        return r.text
    except requests.exceptions.RequestException as e:
        print("Fetch Failed", e)
        return None


def  parse_quotes(html):
    soup = BeautifulSoup(html,"html.parser")
    blocks = soup.find_all("div", class_="quote")
    quotes = []
    for block in blocks:
            quote = block.find("span",class_="text").text.strip()
            quote = quote.replace("\u201c", "").replace("\u201d", "").strip()
            author = block.find("small", class_="author").text.strip()
            meta = block.find("div", class_="tags").find("meta",class_="keywords")
            tags = meta.get("content","").split(",") if meta else []

            if not quote or not author:
                 continue

            quotes.append({
                 "quote": quote,
                 "author": author,
                 "tags": tags
            })
    return quotes

def main():
    all_quotes = []
    pages_to_scrape = 5
    for page in range(1,pages_to_scrape + 1):
        url = BASE_URL.format(page)
        html = fetch_page(url)
        if not html:
            print(f"skipped page{page}")
            continue

        quotes = parse_quotes(html)
        print(f"page {page}: {len(quotes)} quotes")
        all_quotes.extend(quotes)
        time.sleep(1)

    # making sure thst output?folder exists\
    os.makedirs("output",exist_ok=True)



    fieldname = ["quote","author","tags"]
    with open("output/quotes_clean.csv","w",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=fieldname)
        writer.writeheader()

        csv_rows = [{**q, "tags": ", ".join(q["tags"])} for q in all_quotes]
        writer.writerows(csv_rows)

    with open("output/quotes_clean.json","w",encoding="utf-8") as f:
        json.dump(all_quotes,f,indent=2)

    print(f"Done. {len(all_quotes)} quotes saved.")


if __name__ == "__main__":
    main()
# import requests
# from  bs4 import BeautifulSoup

# url = "https://books.toscrape.com/"
# try:
#     r = requests.get(url,timeout=10)
#     r.raise_for_status()
#     soup = BeautifulSoup(r.text,"html.parser")

#     books = soup.find_all("article",class_="product_pod")
#     print("Books on page:", len(books))

#     first = books[0]
#     print("Title:", first.h3.a.get("title"))
#     print("Price:", first.find("p",class_="price_color").text.strip())
#     print("Rating classes:", first.find("p",class_="star-rating")["class"])
#     print("Stock:", first.find("p",class_="instock availability").text.strip())
# except requests.exceptions.RequestException as e:
#     print("Request fail;ed",e)


import requests
from bs4 import BeautifulSoup
import csv 
import json 
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

RATING_MAP = {"One": 1,"Two": 2, "Three": 3, "Four": 4, "Five": 5}

def fetch_page(url):
    try:
        r = requests.get(url,timeout=10)
        r.raise_for_status()
        return r.text
    except requests.exceptions.RequestException as e:
        print("Fetch failed", e)
        return None

def parse_books(html):
    soup = BeautifulSoup(html,"html.parser")
    books = []
    for art in soup.find_all("article", class_="product_pod"):
        title = art.h3.a.get("title","").strip()
        price__text = art.find("p", class_="price_color").text.strip()
        #clean price
        price_clean = price__text.replace("Â","").replace("£","").strip()
        try:
            price = float(price_clean)
        except ValueError:
            price = 0.0


        rating_classes = art.find("p", class_="star-rating")["class"]
        rating = next((RATING_MAP[c] for c in rating_classes if c in RATING_MAP),0)
        link = art.h3.a.get("href", "")

        
        stock = art.find("p",class_="instock availability").text.strip()
        link = art.h3.a.get("href","")

        if  not title or price <= 0:
            continue

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "stock": stock,
            "link": link
        })
    return books

def main():
    all_books = []
    pages_to_scrape = 5

    for page in range(1, pages_to_scrape + 1):
        url = BASE_URL.format(page)
        html = fetch_page(url)
        if not html:
            print(f"Skipped page {page}")
            continue

        books = parse_books(html)
        print(f"page {page}: {len(books)} books")
        all_books.extend(books)
        time.sleep(1) #pause for yapping


    #Save Csv
    fieldname = ["title", "price", "rating", "stock", "link"]
    with open("books_clean.csv", "w",encoding="utf-8",newline="") as f:
        writer = csv.DictWriter(f , fieldnames=fieldname)
        writer.writeheader()
        writer.writerows(all_books)

    #Save JSON
    with open("books_clean.json","w",encoding="utf-8") as f:
        json.dump(all_books,f,indent=2)

    print(f"Done. {len(all_books)} books saved.")

if __name__ == "__main__":
    main()


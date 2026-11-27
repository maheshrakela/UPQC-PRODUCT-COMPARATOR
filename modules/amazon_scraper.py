import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-IN,en;q=0.9"
}

def scrape_amazon(query):
    time.sleep(2)

    url = f"https://www.amazon.in/s?k={query.replace(' ', '+')}"
    response = requests.get(url, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.select("div[data-component-type='s-search-result']")

    results = []

    for product in products[:5]:
        try:
            title = product.select_one("h2 span").text.strip()

            price_whole = product.select_one("span.a-price-whole")
            if not price_whole:
                continue
            price = price_whole.text.replace(",", "")

            rating_tag = product.select_one("span.a-icon-alt")
            rating = rating_tag.text if rating_tag else "No rating"

            link = "https://www.amazon.in" + product.select_one("h2 a")["href"]

            image = product.select_one("img.s-image")["src"]

            results.append({
                "title": title,
                "price": price,
                "rating": rating,
                "link": link,
                "image": image,
                "source": "Amazon"
            })

        except Exception:
            continue

    return results

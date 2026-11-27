import requests # type: ignore
from bs4 import BeautifulSoup # type: ignore
import time
from urllib.parse import quote_plus

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

def _safe_float(x):
    try:
        return float(x)
    except:
        return None

def scrape_amazon(query, max_items=8):
    q = quote_plus(query)
    url = f'https://www.amazon.in/s?k={q}'

    r = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(r.text, 'lxml')

    products = []
    items = soup.select('div[data-component-type="s-search-result"]')

    for item in items[:max_items]:
        title_el = item.select_one('h2 a span')
        price_el = item.select_one('.a-price-whole')
        rating_el = item.select_one('.a-icon-alt')
        link_el = item.select_one('h2 a')

        products.append({
            'title': title_el.text if title_el else 'No title',
            'price': _safe_float(price_el.text.replace(',', '')) if price_el else None,
            'rating': _safe_float(rating_el.text.split()[0]) if rating_el else None,
            'source': 'Amazon',
            'link': 'https://amazon.in' + link_el['href'] if link_el else None
        })

    time.sleep(1)
    return products

def scrape_flipkart(query, max_items=8):
    q = quote_plus(query)
    url = f'https://www.flipkart.com/search?q={q}'

    r = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(r.text, 'lxml')

    products = []
    cards = soup.select('div._1AtVbE')

    for card in cards:
        title = card.select_one('div._4rR01T')
        price = card.select_one('div._30jeq3')
        rating = card.select_one('div._3LWZlK')
        link = card.select_one('a')

        if not title or not price:
            continue

        products.append({
            'title': title.text,
            'price': _safe_float(price.text[1:].replace(',', '')),
            'rating': _safe_float(rating.text) if rating else None,
            'source': 'Flipkart',
            'link': 'https://flipkart.com' + link['href'] if link else None
        })

        if len(products) >= max_items:
            break

    time.sleep(1)
    return products

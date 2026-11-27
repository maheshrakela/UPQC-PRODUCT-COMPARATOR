def sort_by_price(products):
    return sorted(products, key=lambda x: (x['price'] is None, x['price'] or 0))

def sort_by_rating(products):
    return sorted(products, key=lambda x: (x['rating'] is None, -(x['rating'] or 0)))

from datetime import datetime
from dataaccess.product import get_products

def get_expired_products():
    today = datetime.today()
    expired = []
    for p in get_products():
        expire_date = datetime.strptime(p["expire_date"], "%Y-%m-%d")
        if expire_date < today:
            expired.append(p)
    return expired

def get_total_price():
    return sum(p["price"] for p in get_products())

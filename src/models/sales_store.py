import json

SALES_FILE = "storages/sales.json"


def load_sales():
    try:
        with open(SALES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_sales(sales):
    with open(SALES_FILE, "w", encoding="utf-8") as f:
        json.dump(sales, f, indent=4, ensure_ascii=False)


def add_sale(product_name, price, count, payment):
    sales = load_sales()

    sales.append({
        "product": product_name,
        "price": price,
        "count": count,
        "payment": payment  # cash/card
    })

    save_sales(sales)
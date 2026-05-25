import json

FILE_PATH = "storages/products.json"


def load_products():
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_products(products):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(products, file, indent=4, ensure_ascii=False)


def add_product(name, price, count):
    products = load_products()

    new_product = {
        "id": max([p["id"] for p in products], default=0) + 1,
        "name": name,
        "price": float(price),
        "count": int(count)
    }

    products.append(new_product)
    save_products(products)

def update_stock(product_id, new_count):
    products = load_products()

    for p in products:
        if p["id"] == product_id:
            p["count"] = new_count
            break

    save_products(products)


def delete_product(product_id):
    products = load_products()
    products = [p for p in products if p["id"] != product_id]
    save_products(products)


def update_product(product_id, name, price, count):
    products = load_products()

    for p in products:
        if p["id"] == product_id:
            p["name"] = name
            p["price"] = float(price)
            p["count"] = int(count)
            break

    save_products(products)
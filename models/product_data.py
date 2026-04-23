# models/product_data.py

db = {}

def get_product(name):
    return db.get(name.lower())

def save_product(name, data):
    db[name.lower()] = data
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory food items (mock DB)
food_items = [
    {"id": 1, "name": "Burger", "price": 120},
    {"id": 2, "name": "Pizza", "price": 250},
]

@app.route('/')
def home():
    return {
        "message": "Welcome to Food Vendor One-Stop API",
        "available_endpoints": [
            "/menu",
            "/add-item",
        ]
    }

@app.route('/menu')
def menu():
    return {"menu": food_items}

@app.route('/add-item', methods=['POST'])
def add_item():
    data = request.json
    new_item = {
        "id": len(food_items) + 1,
        "name": data.get("name"),
        "price": data.get("price"),
    }
    food_items.append(new_item)
    return {"message": "Item added", "item": new_item}, 201
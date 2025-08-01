
from flask import Flask, jsonify, request
from database import get_all_items, add_item

app = Flask(__name__)

@app.route("/")
def home():
    return "Lost and Found Portal API (SQLite Ready!)"

@app.route("/items", methods=["GET"])
def get_items():
    return jsonify(get_all_items())

@app.route("/items", methods=["POST"])
def post_item():
    data = request.get_json()
    add_item(data)
    return jsonify({"status": "Item added successfully"}), 201

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, jsonify, request
import os
import json

app = Flask(__name__)
DATA_FILE = "books.json"

def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as books:
        return json.load(books)
def save_book(new_book):
    with open(DATA_FILE, "w") as books:
       json.dump(new_book, books, ensure_ascii=False, indent=4)


@app.route("/")
def home():
    return ("this is the homepage of my bookstore\n"
            "you can see a list of all books\n"
            "you can also view the details of a specific book or books\n"
            "you can add a new book, edit an existing book ans also delete a book\n"), 200

@app.route("/book_guide") #ყველა წიგნის სიის დაბრუნება.
def all_book():
        books = load_books()
        return jsonify(books), 200

@app.route("/book/<int:book_id>")  #კონკრეტული წიგნის ნახვა.
def get_book(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            return jsonify(book), 200
    return jsonify({"error": "წიგნი არ არსებობს"}), 404


@app.route("/book", methods=["POST"]) #ახალი წიგნის დამატება.
def add_book():
    new_book = request.json
    books = load_books()
    for book in books:
        if book["id"] == new_book.get("id"):
            return jsonify({"error": "ამ ID-ით წიგნი უკვე არის"}), 400
    books.append(new_book)
    save_book(books)
    return jsonify(new_book),

@app.route("/book/<int:book_id>", methods=["PUT"]) #წიგნის რედაქტირება
def edit_book(book_id):
    books = load_books()
    update_data = request.json

    for book in books:
        if book["id"] == book_id:
            book["title"] =update_data.get("title", book["title"])
            book["author"] = update_data.get("author", book["author"])
            book["rate"] = update_data.get("rate", book["rate"])
            book["status"] = update_data.get("status", book["status"])
            save_books(books)
            return jsonify(update_data), 200

@app.route("/book/<int:book_id>", methods=["DELETE"]) #წიგნის წაშლა.
def delete_book(book_id):
    books = load_books()
    for i, book in enumerate(books):
        if book["id"] == book_id:
            books.pop(i)
            save_book(books)
            return jsonify({"message": "წიგნი წაიშალა"}), 200
    return jsonify({"error": "წიგნი ვერ მოიძებნა"}), 404

if __name__ == "__main__":
    app.run(debug=True)








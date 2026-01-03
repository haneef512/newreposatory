books = {
    "The Great Gatsby": 15.99,
    "To Kill a Mockingbird": 12.49,
    "1984": 10.99,
    "Pride and Prejudice": 9.99,
    "Toby Dick": 8.99
}

backup_books = books.copy()

print("Current inventory:")
for book, price in books.items():
    print(book, "-", price)


print("_____________________________________")
total_value = sum(books.values())
print("Total value of all books:", total_value)


print("_____________________________________")
sold_price = books.pop("1984", None)
if sold_price:
    print("Sold book:", "1984", "for price:", sold_price)
else:
    print("Book not found in inventory")
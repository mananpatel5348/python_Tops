book = {
    "title" : "become a python devloper",
    "description" : "top 10 tips and tricks for python devloper",
    "publication year" : 2026,
    "price" : 150.50
}

print(book)

# access key wise value

print(book["publication year"])

print(book.get("price"))

# update dictionary

book["publication year"] = 2025
print(book)
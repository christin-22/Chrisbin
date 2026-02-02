books = {}

def add_book():
    code = input("Book Code: ")
    title = input("Title: ")
    author = input("Author: ")
    books[code] = {"title": title, "author": author}
    print("Book added.\n")

def view_book():
    code = input("Enter book code: ")
    if code in books:
        print("Title:", books[code]["title"])
        print("Author:", books[code]["author"], "\n")
    else:
        print("Book not found.\n")

def show_all():
    if not books:
        print("No books available.\n")
    for code, info in books.items():
        print(code, "-", info["title"], "by", info["author"])
    print()

while True:
    print("1.Add  2.View  3.All  4.Exit")
    ch = input("Choose: ")
    if ch == "1":
        add_book()
    elif ch == "2":
        view_book()
    elif ch == "3":
        show_all()
    elif ch == "4":
        break
    else:
        print("Invalid choice.\n")

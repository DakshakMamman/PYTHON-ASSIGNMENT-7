"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

library = []

def add_book(**books):

    if 'id' not in books or 'title' not in books or 'author' not in books:
        return "Error: 'id', 'title', and 'author' are required."
    
    for book in library:
        if book['id'] == books['id']:
            return f"Error: Book with ID {books['id']} already exists."
    books['available'] = True

    library.append(books)
    return f"Book '{books['title']}' added successfully!"


def search_books(*search_param):
    """Search books by keywords in title or author."""
    results = []
    for book in library:
        for term in search_param:
            if term.lower() in book['title'].lower() or term.lower() in book['author'].lower():
                results.append(book)
                break  
    return results


def borrow_book(book_id):
    for book in library:
        if book['id'] == book_id:
            if book['available']:
                book['available'] = False
                return f"You borrowed '{book['title']}'."
            else:
                return f"Book '{book['title']}' is not available."
    return "Book not found."




print(add_book(id=1, title="things fall apart", author="Chenue Achebe", year=1949, genre="Novel"))
print(add_book(id=2, title="Power of Vision", author="Miles Monroe"))

print("Search results:", search_books("things fall apart"))
print(borrow_book(1))
print(borrow_book(1))

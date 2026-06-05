from app.basemodel.shcemas import Book
from app.db import getBook, getUser,save
from app.filepath import BOOKPATH, USERPATH

books = getBook()

def addBook(book: Book):
    books = getBook()
    # store a serializable mapping instead of the Pydantic model
    try:
        books[book.id] = book.dict()
    except Exception:
        books[book.id] = getattr(book, 'model_dump', lambda: book.__dict__)()
    save(books, BOOKPATH)
    return f"Successfully added {book}"

def review():
    books = getBook()
    for key,val in enumerate(books):
        if books[val]["stock"] <= 0:
            books[val]["avail"] = False
            books[val]["stock"] = 0
        else:
            books[val]["avail"] = True
    save(books, BOOKPATH)
    return "Review Done!"
    
def Borrow(title: str, username: str):
    books = getBook()
    users = getUser()
    for index, key in enumerate(users):
        if users[key]["name"] == username:
            users[key]["borrow"].append(title)
            break
    for index, key in enumerate(books):
        if books[key]["title"] == title:
            books[key]["stock"] -= 1
            break
    save(users, USERPATH)
    save(books, BOOKPATH)
    return f"{username} has borrow {title}"

def ReturnBook(title: str, username: str):
    books = getBook()
    users = getUser()
    for index, key in enumerate(users):
        if users[key]["name"] == username:
            users[key]["borrow"].remove(title)
            break
    for index, key in enumerate(books):
        if books[key]["title"] == title:
            books[key]["stock"] += 1
            break
    save(users, USERPATH)
    save(books, BOOKPATH)
    return f"{username} has return {title}"
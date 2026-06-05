import json
from json import JSONDecodeError
from app.filepath import BOOKPATH, USERPATH

def getBook():
    try:
        with open(BOOKPATH, 'r') as f:
            books = json.load(f)
        return books
    except (FileNotFoundError, JSONDecodeError):
        books = {}
        return books

def getUser():
    try:
        with open(USERPATH, 'r') as f:
            users = json.load(f)
        return users
    except (FileNotFoundError, JSONDecodeError):
        users = {}
        return users
    
def save(book: dict, file_path):
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(book, f, indent=2)
    except (FileNotFoundError, JSONDecodeError, TypeError, OSError) as e:
        return f"Error: {e}"

    
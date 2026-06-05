import os
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.services.bookservice import addBook, review, Borrow, ReturnBook
from app.services.loginService import login
from app.basemodel.shcemas import Book, Contact, User, LoginRequest

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://keanghongtang-afk.github.io",
        "http://localhost:5174",
        "http://localhost:3000",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/books")
def add_book(
    id: str = Form(...),
    title: str = Form(...),
    author: str = Form(...),
    stock: int = Form(...),
    cover: str = Form(...)
    ):
    try:
        book = Book(id=id, title=title, author=author, stock=stock, cover=cover)
        return addBook(book)
    except Exception as e:
        return f"Error: {e}"

@app.put("/books")
def reviewStock():
    return review()

@app.post("/borrow")
def borrowBook(
    title: str = Form(...),
    user: str = Form(...)
    ):
    return Borrow(title, user)

@app.post("/return")
def returnBook(
    title: str = Form(...),
    user: str = Form(...)
    ):
    return ReturnBook(title, user)

@app.post("/login")
def user_login(request: LoginRequest):
    return login(request)
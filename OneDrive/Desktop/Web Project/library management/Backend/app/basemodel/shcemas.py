from pydantic import BaseModel
from fastapi import FastAPI, File, UploadFile, Form
from typing import Optional

class Book(BaseModel):
    id: str 
    title: str
    author: str
    genre: str
    avail: bool
    stock: int
    
class Contact(BaseModel):
    email: str
    phone: str
    
class User(BaseModel):
    id: str
    name: str
    email: str
    password: str
    contact: Contact 
    status: bool 
    borrow: list 
    
class LoginRequest(BaseModel):
    email: str
    password: str
    device_id: str | None = None

class SignInRequest(BaseModel):
    name: str
    email: str
    password: str
    phone: str
    
    
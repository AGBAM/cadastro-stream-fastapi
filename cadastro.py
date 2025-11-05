from fastapi import FastAPI, HTTPException, APIRouter
from pydantic import BaseModel, EmailStr
from typing import List
import json
import os

cadastro_routh=APIRouter(prefix='/cadastros',tags=['cadastro'])

DATA_FILE = "cadastros.json"

class User(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

def load_users():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

@cadastro_routh.get("/users/", response_model=List[UserResponse])
def list_users():
    users = load_users()
    return users


@cadastro_routh.post("/users/", response_model=UserResponse)
def create_user(user: User):
    users = load_users()

    if any(u["email"] == user.email for u in users):
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    user_id = max([u["id"] for u in users], default=0) + 1
    user_dict = user.model_dump()
    user_dict["id"] = user_id
    users.append(user_dict)
    save_users(users)
    return user_dict
import time
import jwt
from fastapi import FastAPI, Depends, File, HTTPException, UploadFile, Form
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta, timezone
import os
import shutil

# Завдання 2. Базова аутентифікація в FastAPI
# Створіть FastAPI додаток з:
# 1.Ендпоінтом /login що приймає username та password i повертає JWT токен
# 2. Захищеним ендпоінтом /profile що повертає інформацію про поточного користувача
# 3. Функцією перевірки токена
# Вимоги:
# Використовуйте фіксовані дані користувача: username="admin", password="secret"
# Токен повинен містити user_id, username та час закінчення дії (1 година)
# При неправильному токені повертайте НТТР 401

app = FastAPI()

username = "admin"
password = "secret"
user_id = 1


SECRET_KEY = "ajsealhrsjbt4kgodkb4tbd4krgbdtb4nfe4r4erk"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

    # def create_access_token(user_id: int, username: str, role: str):
    #     expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    #     payload = {
    #     "user_id": user_id,
    #     "username": username,
    #     "role": role,
    #     "exp": expire
    #     }

    #     return jwt.encode(key=SECRET_KEY, payload=payload, algorithm="HS256")

def create_access_token_two(user_id: int, username: str, password: str):
    expire = int(time.time()) + 60 * 60
    payload = {
    "user_id": user_id,
    "username": username,
    "password": password,
    "exp": expire
    }

    return jwt.encode(key=SECRET_KEY, payload=payload, algorithm="HS256")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        user_id = payload.get("user_id")
        username = payload.get("username")

    except jwt.PyJWKError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"user_id": user_id, "username": username, "password": password}
    


@app.get("/login")
def login(username: str, password: str):
    if username == "admin" and password == "secret":
        return {"token": create_access_token_two(user_id=1, username=username, password=password)}
    else:
        return {"error": "Invalid credentials"}


@app.get("/profile")
def get_profile(token: str = Depends(oauth2_scheme)):
    return get_current_user(token)


    




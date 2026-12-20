import logging
from fastapi import FastAPI, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from typing import List
import jwt
import requests

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Пример базы данных пользователей
users_db = {
    "user1": {"username": "user1", "full_name": "User One", "hashed_password": "fakehashedsecret"},
    "user2": {"username": "user2", "full_name": "User Two", "hashed_password": "fakehashedsecret2"}
}

# Пример базы данных токенов
tokens_db = {
    "user1": {"tokens": 100},
    "user2": {"tokens": 150}
}

class Token(BaseModel):
    username: str

class TokenData(BaseModel):
    username: str = None

class Brand(BaseModel):
    name: str
    service: str

@app.post("/token")
async def login(token: Token):
    user = users_db.get(token.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or token")
    return {"access_token": jwt.encode({"sub": user["username"]}, "secret", algorithm="HS256"), "token_type": "bearer"}

@app.post("/brands/")
async def create_brand(brand: Brand, token: str = Depends(oauth2_scheme)):
    # Проверка токена
    try:
        payload = jwt.decode(token, "secret", algorithms=["HS256"])
    except jwt.exceptions.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Уменьшение количества токенов у пользователя
    user = users_db.get(payload['sub'])
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    tokens = tokens_db.get(payload['sub'])
    if not tokens or tokens['tokens'] <= 0:
        raise HTTPException(status_code=403, detail="Not enough tokens")

    tokens['tokens'] -= 1
    tokens_db[payload['sub']] = tokens

    # Отправка запроса к API ИИ-нейросети
    try:
        response = requests.get(f"https://api.ai-service.com/{brand.service}/search", params={"query": brand.name})
        response.raise_for_status()
        logger.info(f"Brand {brand.name} checked in {brand.service}")
        return {"status": "success", "response": response.json()}
    except requests.RequestException as e:
        logger.error(f"Error checking brand {brand.name} in {brand.service}: {e}")
        raise HTTPException(status_code=500, detail="Error checking brand")

@app.get("/users/me")
async def read_users_me(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, "secret", algorithms=["HS256"])
    except jwt.exceptions.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = users_db.get(payload['sub'])
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return {"username": user["username"], "full_name": user["full_name"], "tokens": tokens_db.get(user["username"])["tokens"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
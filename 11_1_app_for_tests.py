from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI()
db: Dict[int, dict] = {}
counter = 1

class UserIn(BaseModel):
    name: str
    age: int
    email: str

class UserOut(BaseModel):
    id: int
    name: str
    age: int
    email: str

@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    global counter
    user_id = counter
    counter += 1
    db[user_id] = user.dict()
    return {"id": user_id, **db[user_id]}

@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}

@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    del db[user_id]
    return
import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel
from itertools import count
from threading import Lock

fake = Faker()

app = FastAPI()
db: dict[int, dict] = {}

_id_seq = count(start=1)
_id_lock = Lock()

def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)

class UserIn(BaseModel):
    username: str
    age: int

class UserOut(BaseModel):
    id: int
    username: str
    age: int

@app.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}

@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}

@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)

@pytest.fixture(autouse=True)
def clean_db():
    db.clear()
    yield

@pytest.fixture
async def async_client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_create_user(async_client, clean_db):
    user_data = {"username": fake.user_name(), "age": fake.random_int(min=18, max=99)}
    response = await async_client.post("/users", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == user_data["username"]
    assert data["age"] == user_data["age"]
    assert "id" in data

@pytest.mark.asyncio
async def test_get_existing_user(async_client, clean_db):
    create = await async_client.post("/users", json={"username": "testuser", "age": 25})
    user_id = create.json()["id"]
    response = await async_client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

@pytest.mark.asyncio
async def test_get_nonexistent_user(async_client, clean_db):
    response = await async_client.get("/users/99999")
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_delete_existing_user(async_client, clean_db):
    create = await async_client.post("/users", json={"username": "todelete", "age": 30})
    user_id = create.json()["id"]
    delete = await async_client.delete(f"/users/{user_id}")
    assert delete.status_code == 204
    get = await async_client.get(f"/users/{user_id}")
    assert get.status_code == 404

@pytest.mark.asyncio
async def test_delete_nonexistent_user(async_client, clean_db):
    response = await async_client.delete("/users/99999")
    assert response.status_code == 404

@pytest.mark.asyncio
async def test_multiple_users(async_client, clean_db):
    users = []
    for _ in range(3):
        user = {"username": fake.user_name(), "age": fake.random_int(min=18, max=99)}
        response = await async_client.post("/users", json=user)
        assert response.status_code == 201
        users.append(response.json())
    
    for user in users:
        response = await async_client.get(f"/users/{user['id']}")
        assert response.status_code == 200
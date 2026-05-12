import pytest
import importlib.util
import os
from fastapi.testclient import TestClient

spec = importlib.util.spec_from_file_location("app_for_tests", os.path.join(os.path.dirname(__file__), "app_for_tests.py"))
app_for_tests = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_for_tests)

app = app_for_tests.app
db = app_for_tests.db
counter = app_for_tests.counter

client = TestClient(app)

def test_create_user():
    response = client.post("/users", json={"name": "John", "age": 25, "email": "john@test.com"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "John"
    assert data["age"] == 25
    assert "id" in data

def test_get_existing_user():
    create = client.post("/users", json={"name": "Jane", "age": 30, "email": "jane@test.com"})
    user_id = create.json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Jane"

def test_get_nonexistent_user():
    response = client.get("/users/99999")
    assert response.status_code == 404

def test_delete_existing_user():
    create = client.post("/users", json={"name": "Bob", "age": 40, "email": "bob@test.com"})
    user_id = create.json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 204
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404

def test_delete_nonexistent_user():
    response = client.delete("/users/99999")
    assert response.status_code == 404
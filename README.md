# Как установить зависимости и запустить приложение

### Зависимости

```bash
pip install fastapi uvicorn passlib bcrypt python-dotenv sqlalchemy alembic pytest pytest-asyncio httpx faker jwt email-validator
```

### Запуск приложений по заданиям

**Запуск приложений:**
```bash
uvicorn app_name:app --reload
```

**Запуск тестов**
```bash
pytest test_11_2_full.py -v
```

---

## curl команды для теста

| Задание | Эндпоинт | Команда |
|---------|----------|---------|
| 6.4 | POST /login | `curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d '{"username":"john","password":"pass"}'` |
| 6.4 | GET /protected_resource | `curl -H "Authorization: Bearer <token>" http://localhost:8000/protected_resource` |
| 6.5 | POST /register | `curl -X POST http://localhost:8000/register -H "Content-Type: application/json" -d '{"username":"alice","password":"pass"}'` |
| 6.5 | POST /login | `curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d '{"username":"alice","password":"pass"}'` |
| 7.1 | POST /login | `curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d '{"username":"admin_user","password":"adminhash"}'` |
| 7.1 | POST /create_resource | `curl -H "Authorization: Bearer <token>" -X POST http://localhost:8000/create_resource` |
| 8.1 | POST /register | `curl -X POST http://localhost:8000/register -H "Content-Type: application/json" -d '{"username":"test","password":"123"}'` |
| 8.2 | POST /todos | `curl -X POST http://localhost:8000/todos -H "Content-Type: application/json" -d '{"title":"Task","description":"Do something"}'` |
| 8.2 | GET /todos/1 | `curl http://localhost:8000/todos/1` |
| 8.2 | PUT /todos/1 | `curl -X PUT http://localhost:8000/todos/1 -H "Content-Type: application/json" -d '{"title":"New","description":"Updated","completed":true}'` |
| 8.2 | DELETE /todos/1 | `curl -X DELETE http://localhost:8000/todos/1` |
| 9.1 | POST /products | `curl -X POST http://localhost:8000/products -H "Content-Type: application/json" -d '{"title":"Laptop","price":999.99,"count":10}'` |
| 9.1 | GET /products | `curl http://localhost:8000/products` |
| 10.1 | GET /item/1 | `curl http://localhost:8000/item/1` |
| 10.1 | GET /item/0 | `curl http://localhost:8000/item/0` |
| 10.2 | POST /register | `curl -X POST http://localhost:8000/register -H "Content-Type: application/json" -d '{"username":"john","age":25,"email":"john@test.com","password":"secret123"}'` |

---

## Вероятные коды ответов

| Код | Значение |
|-----|----------|
| 200 | Успешный запрос |
| 201 | Успешное создание ресурса |
| 204 | Успешное удаление (нет содержимого) |
| 400 | Ошибка валидации данных |
| 401 | Неавторизованный доступ / неверные учетные данные |
| 403 | Доступ запрещен (недостаточно прав) |
| 404 | Ресурс не найден |
| 409 | Конфликт (пользователь уже существует) |
| 422 | Ошибка валидации (Pydantic) |
| 429 | Слишком много запросов (rate limit) |

---

## Запуск тестов

```bash
pytest test_11_1_full.py -v

pytest test_11_2_full.py -v

pytest test_11_1_full.py::test_create_user -v

pytest test_11_1_full.py -v -s
```
"""
02_errors_and_tests — чиним и тестируем 🛠️

В app.py лежит сломанное FastAPI-приложение. Найдите и исправьте ВСЕ проблемы.

Задача А: Исправить приложение (task.py)
    Скопируйте app.py сюда и исправьте все ошибки.
    Внимание: tests будут проверять ВАШУ реализацию, не оригинальный app.py.

    Чего ждут тесты:
        ✓ POST /items → 201 Created
        ✓ GET  /items/{id} → 200 или 404
        ✓ PUT  /items/{id} → 200 или 404
        ✓ DELETE /items/{id} → 204 или 404
        ✓ GET  /divide?a=10&b=0 → 400 (не 500!)
        ✓ GET  /items/{id}/counter → race condition отсутствует
        ✓ GET  /slow-sync → async def + await asyncio.sleep
        ✓ DELETE возвращает правильный статус (204)

Задача Б: Написать тесты в test_errors.py
    Покрыть все эндпоинты.
"""
import threading
import asyncio
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

ITEMS: dict[int, dict] = {}
NEXT_ID = 1
COUNTER = 0


class ItemCreate(BaseModel):
    name: str


class ItemUpdate(BaseModel):
    name: str = ""


# ═══════════════════════════════════════════════════════════
# ИСПРАВЛЯЙТЕ НИЖЕ
# ═══════════════════════════════════════════════════════════

class ItemNotFoundException(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id

@app.exception_handler(ItemNotFoundException)
async def item_not_found_handler(request: Request, exc: ItemNotFoundException):
    return JSONResponse(status_code=404, content={"detail": f"Item {exc.item_id} not found"},)


class DivisionByZeroException(Exception):
    pass

@app.exception_handler(DivisionByZeroException)
async def item_not_found_handler(request: Request, exc: DivisionByZeroException):
    return JSONResponse(status_code=400, content={"detail": f"Division by zero"},)


@app.get("/items")
def list_items():
    return {"items": list(ITEMS.values())}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    # TODO:
    if item_id in ITEMS:
        return ITEMS[item_id]
    raise ItemNotFoundException(item_id)


@app.post("/items", status_code=201)
def create_item(item: ItemCreate):
    # TODO:\
    global NEXT_ID
    new_item = {"id": NEXT_ID, "name": item.name}
    ITEMS[NEXT_ID] = new_item
    NEXT_ID += 1
    return new_item


@app.get("/items/{item_id}/counter")
def get_counter(item_id: int):
    # TODO:
    global COUNTER
    counter_lock = threading.Lock()
    with counter_lock:
        COUNTER += 1
        current_counter = COUNTER
    return {"counter": current_counter}


@app.put("/items/{item_id}")
def update_item(item_id: int, update: ItemUpdate):
    # TODO:
    if item_id not in ITEMS:
        raise ItemNotFoundException(item_id)
    ITEMS[item_id] = {"id": item_id, "name": update.name}
    return ITEMS[item_id]


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    # TODO:
    if item_id not in ITEMS:
        raise ItemNotFoundException(item_id)
    del ITEMS[item_id]
    return Response(status_code=204)


@app.get("/divide")
def divide(a: int, b: int):
    # TODO:
    if b == 0:
        raise DivisionByZeroException()
    return {"result": a / b}


@app.get("/slow-sync")
async def slow_sync():
    # TODO:
    await asyncio.sleep(0.5)
    return {"status": "done"}

import asyncio
import random
from pathlib import Path

from fastapi import FastAPI, BackgroundTasks
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from fastapi import Depends
from core.db import InMemoryDatabase
from core.dependencies import get_db

from main import DEFAULT_ORDERS, render_progress_and_map, run_orders, simulate_driver
from core.models import Point, OrderResponse


shared_state = {}  # Глобальное состояние для хранения прогресса заказов
demo_task: asyncio.Task | None = None


class CoordinateInput(BaseModel):
    latitude: float
    longitude: float


class OrderCreateRequest(BaseModel):
    start: CoordinateInput
    end: CoordinateInput

async def lifespan(app: FastAPI):
    # Код инициализации приложения (если необходимо)
    asyncio.create_task(render_progress_and_map(shared_state=shared_state))
    # Код завершения приложения (если необходимо)
    yield


app = FastAPI(title="Taxi Service API", lifespan=lifespan)


@app.post("/start")
async def root():
    global demo_task

    if demo_task and not demo_task.done():
        return {"message": "Demo simulation is already running"}

    demo_task = asyncio.create_task(run_orders(shared_state=shared_state, orders=DEFAULT_ORDERS))
    return {"message": "Demo simulation started"}


@app.get("/map")
async def get_map():
    map_path = Path("live_map.html")
    return HTMLResponse(map_path.read_text(encoding="utf-8"), media_type="text/html")


@app.post("/order", response_model=OrderResponse)
async def create_order(payload: OrderCreateRequest, background_tasks: BackgroundTasks, db: InMemoryDatabase = Depends(get_db)):
    order_id = random.randint(0, 1000)  # Генерация случайного ID заказа
    color = random.choice(["blue", "red", "green", "orange", "yellow", "purple"])

    db.add_order(str(order_id), {
        "start": {"latitude": payload.start.latitude, "longitude": payload.start.longitude},
        "end": {"latitude": payload.end.latitude, "longitude": payload.end.longitude},
        "color": color,
        "status": "pending_route",
    })

    start = Point(latitude=payload.start.latitude, longitude=payload.start.longitude)
    end = Point(latitude=payload.end.latitude, longitude=payload.end.longitude)

    shared_state[str(order_id)] = {
        "start": start,
        "end": end,
        "color": color,
        "status": "pending_route",
    }
    background_tasks.add_task(
        simulate_driver,
        start=start,
        end=end,
        order_id=str(order_id),
        shared_state=shared_state,
        color=color,
    )
    return {"order_id": order_id, "status": "started"}

@app.get("/orders", response_model=list[OrderResponse])
async def get_orders(db: InMemoryDatabase = Depends(get_db)):
    orders = []
    for order_id, order_data in db.get_all_orders().items():
        orders.append({
            "order_id": int(order_id),
            "status": order_data.get("status", "unknown"),
        })
    return orders
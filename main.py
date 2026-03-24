import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import redis.asyncio as redis

from app.config import sensors_config
from app.simulator import run_simulator

redis_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

@asynccontextmanager
async def lifespan(app: FastAPI):
    simulator_task = asyncio.create_task(run_simulator(redis_client, sensors_config))
    print("Симулятор запущено.")
    
    yield
    
    simulator_task.cancel()
    await redis_client.close()
    print("Сервер та симулятор зупинено.")

app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return RedirectResponse(url="/static/index.html")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await redis_client.hgetall("npp_sensors:latest")
            if data:
                await websocket.send_json(data)
            await asyncio.sleep(1)
            
    except WebSocketDisconnect:
        print("Клієнт відключився")
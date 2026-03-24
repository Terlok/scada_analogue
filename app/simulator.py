import asyncio
import random
import time

async def run_simulator(redis_client, config):
    try:
        while True:
            current_data = {"timestamp": str(time.time())}
            
            for sensor, cfg in config.items():
                if cfg["type"] == "analog":
                    change = random.uniform(-cfg["step"], cfg["step"])
                    new_val = max(cfg["min"], min(cfg["max"], cfg["val"] + change))
                    config[sensor]["val"] = new_val
                    current_data[sensor] = str(round(new_val, 3))
                    
                elif cfg["type"] == "discrete":
                    if random.random() < 0.05:
                        current_index = cfg["states"].index(cfg["val"])
                        step = random.choice([-1, 1])
                        new_index = max(0, min(len(cfg["states"]) - 1, current_index + step))
                        config[sensor]["val"] = cfg["states"][new_index]
                    current_data[sensor] = str(config[sensor]["val"])
                    
                elif cfg["type"] == "digital":
                    probability = 0.001 if "alarm" in sensor else 0.01
                    if random.random() < probability:
                        config[sensor]["val"] = 1 - cfg["val"]
                    current_data[sensor] = str(config[sensor]["val"])

            await redis_client.hset("npp_sensors:latest", mapping=current_data)
            await redis_client.xadd("npp_sensors:stream", current_data, maxlen=10000)

            await asyncio.sleep(0.1)
            
    except asyncio.CancelledError:
        print("Роботу симулятора завершено.")
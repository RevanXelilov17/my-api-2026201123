from fastapi import FastAPI, HTTPException

app = FastAPI(title="Revan's Sensor API", version="1.0.0")

sensors = [
    {"id": 1, "sensor": "S36-1", "city": "Lənkəran", "avg_temp": 12.48, "max_pm25": 44.3},
    {"id": 2, "sensor": "S36-2", "city": "Lənkəran", "avg_temp": 13.00, "max_pm25": 47.7},
    {"id": 3, "sensor": "S36-3", "city": "Lənkəran", "avg_temp": 12.25, "max_pm25": 41.8},
    {"id": 4, "sensor": "S36-4", "city": "Lənkəran", "avg_temp": 10.04, "max_pm25": 40.3},
    {"id": 5, "sensor": "S36-5", "city": "Lənkəran", "avg_temp": 11.11, "max_pm25": 45.6},
    {"id": 6, "sensor": "S36-6", "city": "Lənkəran", "avg_temp": 10.27, "max_pm25": 59.5},
]

@app.get("/")
def home():
    return {
        "message": "API işləyir!",
        "endpoints": ["/sensors", "/sensors/{sensor_id}", "/docs"]
    }

@app.get("/sensors")
def get_sensors():
    return {"count": len(sensors), "data": sensors}

@app.get("/sensors/{sensor_id}")
def get_sensor(sensor_id: int):
    for s in sensors:
        if s["id"] == sensor_id:
            return s
    raise HTTPException(status_code=404, detail="Sensor tapılmadı")

@app.post("/sensors")
def add_sensor(sensor: dict):
    sensors.append(sensor)
    return {"message": "Əlavə olundu", "data": sensor}
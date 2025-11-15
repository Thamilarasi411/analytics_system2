# ingestion_service/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import redis
import json

app = FastAPI()
DATABASE_URL = "postgresql://postgres:password@localhost:5432/analytics_db"

redis_client = redis.Redis(host="localhost", port=6379, db=0)

class Event(BaseModel):
    site_id: str
    event_type: str
    path: str
    user_id: str
    timestamp: str

@app.post("/event")
async def ingest_event(event: Event):
    redis_client.lpush("events_queue", json.dumps(event.dict()))
    return {"status": "success", "message": "Event received"}

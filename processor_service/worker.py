# processor_service/worker.py
import redis, json
from database import SessionLocal
from models import Event as EventModel
from datetime import datetime

redis_client = redis.Redis(host="localhost", port=6379, db=0)

def process_events():
    db = SessionLocal()

    while True:
        raw_event = redis_client.rpop("events_queue")
        if not raw_event:
            continue

        data = json.loads(raw_event)

        event = EventModel(
            site_id=data["site_id"],
            event_type=data["event_type"],
            path=data["path"],
            user_id=data["user_id"],
            timestamp=datetime.fromisoformat(data["timestamp"].replace("Z", "+00:00"))
        )

        db.add(event)
        db.commit()

if __name__ == "__main__":
    print("Worker started...")
    process_events()

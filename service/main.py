# reporting_service/main.py
from fastapi import FastAPI
from database import SessionLocal
from models import Event
from sqlalchemy import func

app = FastAPI()

@app.get("/stats")
def get_stats(site_id: str, date: str = None):
    db = SessionLocal()

    query = db.query(Event).filter(Event.site_id == site_id)

    if date:
        query = query.filter(func.date(Event.timestamp) == date)

    total_views = query.count()
    unique_users = query.distinct(Event.user_id).count()

    top_paths = (
        db.query(Event.path, func.count(Event.path).label("views"))
        .filter(Event.site_id == site_id)
        .group_by(Event.path)
        .order_by(func.count(Event.path).desc())
        .limit(3)
        .all()
    )

    return {
        "site_id": site_id,
        "date": date,
        "total_views": total_views,
        "unique_users": unique_users,
        "top_paths": [
            {"path": p[0], "views": p[1]} for p in top_paths
        ]
    }

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db
from schemas import MessageSchema

app = FastAPI(title="VolunteerConnect Analytics API")


# =========================
# HEALTH CHECK
# =========================
@app.get("/")
def root():
    return {"status": "API running"}


# =========================
# TOP PRODUCTS (YOLO OUTPUT)
# =========================
@app.get("/api/reports/top-products")
def top_products(db: Session = Depends(get_db)):
    query = """
    SELECT label, COUNT(*) AS total_mentions
    FROM fct_image_detections
    GROUP BY label
    ORDER BY total_mentions DESC
    LIMIT 10;
    """

    result = db.execute(text(query)).fetchall()

    return [
        {"label": r[0], "total_mentions": r[1]}
        for r in result
    ]


# =========================
# CHANNEL ACTIVITY
# =========================
@app.get("/api/channels/{channel_name}/activity")
def channel_activity(channel_name: str, db: Session = Depends(get_db)):
    query = """
    SELECT channel, COUNT(*) AS total_messages
    FROM raw_telegram_messages
    WHERE channel = :channel
    GROUP BY channel;
    """

    result = db.execute(text(query), {"channel": channel_name}).fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="Channel not found")

    return {
        "channel": result[0],
        "total_messages": result[1]
    }


# =========================
# SEARCH MESSAGES
# =========================
@app.get("/api/search/messages")
def search_messages(q: str, db: Session = Depends(get_db)):
    query = """
    SELECT message_id, channel, text, date, views
    FROM raw_telegram_messages
    WHERE text ILIKE :query
    LIMIT 20;
    """

    result = db.execute(text(query), {"query": f"%{q}%"}).fetchall()

    return [
        {
            "message_id": r[0],
            "channel": r[1],
            "text": r[2],
            "date": r[3],
            "views": r[4],
        }
        for r in result
    ]


# =========================
# VISUAL CONTENT REPORT
# =========================
@app.get("/api/reports/visual-content")
def visual_content_report(db: Session = Depends(get_db)):
    query = """
    SELECT image_type, COUNT(*) as total
    FROM fct_image_detections
    GROUP BY image_type;
    """

    result = db.execute(text(query)).fetchall()

    return [
        {"image_type": r[0], "total": r[1]}
        for r in result
    ]
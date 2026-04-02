from __future__ import annotations

from collections import Counter
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import QueryLog
from app.schemas import StatsResponse

router = APIRouter(tags=["stats"])

STOP_WORDS = {
    "how",
    "many",
    "in",
    "the",
    "a",
    "an",
    "is",
    "are",
    "to",
    "of",
    "for",
    "and",
    "on",
    "by",
    "list",
}


@router.get("/stats", response_model=StatsResponse)
def get_stats(db: Session = Depends(get_db)):
    logs = db.query(QueryLog).all()
    total_queries = len(logs)

    words = []
    for log in logs:
        for token in log.question.lower().split():
            token = "".join(ch for ch in token if ch.isalnum())
            if token and token not in STOP_WORDS:
                words.append(token)

    common_keywords = [{"keyword": k, "count": v} for k, v in Counter(words).most_common(5)]

    slowest = None
    if logs:
        entry = max(logs, key=lambda x: x.execution_time_ms)
        slowest = {
            "question": entry.question,
            "sql": entry.sql,
            "execution_time_ms": entry.execution_time_ms,
        }

    return StatsResponse(
        total_queries=total_queries,
        common_keywords=common_keywords,
        slowest_query=slowest,
    )

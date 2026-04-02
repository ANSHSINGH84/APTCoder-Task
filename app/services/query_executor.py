from __future__ import annotations

from typing import Any
from sqlalchemy import text
from sqlalchemy.orm import Session


class QueryExecutionError(RuntimeError):
    pass


def execute_select_sql(db: Session, sql: str) -> Any:
    try:
        result = db.execute(text(sql))
        rows = result.fetchall()
        keys = list(result.keys())
    except Exception as exc:
        raise QueryExecutionError(f"SQL execution failed: {exc}") from exc

    if not rows:
        return []

    # Return scalar for 1x1 responses, else list[dict].
    if len(rows) == 1 and len(keys) == 1:
        return rows[0][0]

    return [dict(zip(keys, row)) for row in rows]

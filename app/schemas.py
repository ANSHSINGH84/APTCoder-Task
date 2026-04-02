from __future__ import annotations

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)


class QueryResponse(BaseModel):
    question: str
    generated_sql: str
    result: Any
    execution_time_ms: int


class StatsResponse(BaseModel):
    total_queries: int
    common_keywords: List[Dict[str, Any]]
    slowest_query: Optional[Dict[str, Any]]

from __future__ import annotations

import time
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import QueryLog
from app.schemas import QueryRequest, QueryResponse
from app.services.nlp_to_sql import NLPToSQLService, NLPSQLValidationError
from app.services.query_executor import execute_select_sql, QueryExecutionError

router = APIRouter(tags=["query"])
nlp_service = NLPToSQLService()


@router.post("/query", response_model=QueryResponse)
def ask_query(payload: QueryRequest, db: Session = Depends(get_db)):
    try:
        sql = nlp_service.question_to_sql(payload.question)
        sql = nlp_service.validate_safe_select(sql)
    except NLPSQLValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    start = time.perf_counter()
    try:
        result = execute_select_sql(db, sql)
    except QueryExecutionError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    elapsed_ms = int((time.perf_counter() - start) * 1000)

    db.add(
        QueryLog(
            question=payload.question,
            sql=sql,
            execution_time_ms=elapsed_ms,
        )
    )
    db.commit()

    return QueryResponse(
        question=payload.question,
        generated_sql=sql,
        result=result,
        execution_time_ms=elapsed_ms,
    )

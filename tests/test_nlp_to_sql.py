from datetime import datetime, UTC
from app.services.nlp_to_sql import NLPToSQLService, NLPSQLValidationError


def test_question_to_sql_python_year():
    svc = NLPToSQLService()
    sql = svc.question_to_sql("How many students enrolled in Python courses in 2024?")
    assert "select count" in sql.lower()
    assert "2024" in sql


def test_reject_non_select_sql():
    svc = NLPToSQLService()
    try:
        svc.validate_safe_select("DELETE FROM students")
        assert False, "Expected NLPSQLValidationError"
    except NLPSQLValidationError:
        assert True


def test_extract_year_rejects_future_year():
    svc = NLPToSQLService()
    future_year = datetime.now(UTC).year + 1
    assert svc._extract_year(f"in {future_year}") is None

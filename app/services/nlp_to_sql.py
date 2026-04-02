from __future__ import annotations

import re
from datetime import datetime, UTC


class NLPSQLValidationError(ValueError):
    pass


class NLPToSQLService:
    ALLOWED_PREFIX = "select"
    FORBIDDEN = {"drop", "delete", "update", "insert", "alter", "truncate", "create", "attach", "pragma"}

    def question_to_sql(self, question: str) -> str:
        text = question.strip().lower()

        if "how many" in text and "enrolled" in text and "python" in text:
            year = self._extract_year(text)
            if year:
                return (
                    "SELECT COUNT(DISTINCT s.id) AS student_count "
                    "FROM students s "
                    "JOIN enrollments e ON s.id = e.student_id "
                    "JOIN courses c ON c.id = e.course_id "
                    f"WHERE LOWER(c.name) LIKE '%python%' AND strftime('%Y', e.enrolled_at) = '{year}'"
                )
            return (
                "SELECT COUNT(DISTINCT s.id) AS student_count "
                "FROM students s "
                "JOIN enrollments e ON s.id = e.student_id "
                "JOIN courses c ON c.id = e.course_id "
                "WHERE LOWER(c.name) LIKE '%python%'"
            )

        if ("total students" in text) or ("how many students" in text and "enrolled" not in text):
            return "SELECT COUNT(*) AS total_students FROM students"

        if "list students" in text and "python" in text:
            return (
                "SELECT DISTINCT s.id, s.name, s.grade "
                "FROM students s "
                "JOIN enrollments e ON s.id = e.student_id "
                "JOIN courses c ON c.id = e.course_id "
                "WHERE LOWER(c.name) LIKE '%python%' "
                "ORDER BY s.id"
            )

        if "courses" in text and ("category" in text or "by category" in text):
            return (
                "SELECT category, COUNT(*) AS total_courses "
                "FROM courses "
                "GROUP BY category "
                "ORDER BY total_courses DESC"
            )

        if "enrollments" in text and ("per course" in text or "by course" in text):
            return (
                "SELECT c.name AS course_name, COUNT(e.id) AS total_enrollments "
                "FROM courses c "
                "LEFT JOIN enrollments e ON c.id = e.course_id "
                "GROUP BY c.id, c.name "
                "ORDER BY total_enrollments DESC"
            )

        raise NLPSQLValidationError("Could not map question to SQL using current rules.")

    def validate_safe_select(self, sql: str) -> str:
        normalized = re.sub(r"\s+", " ", sql.strip()).lower()
        if not normalized.startswith(self.ALLOWED_PREFIX):
            raise NLPSQLValidationError("Only SELECT queries are allowed.")
        if ";" in normalized:
            raise NLPSQLValidationError("Multiple statements are not allowed.")
        forbidden_hits = [kw for kw in self.FORBIDDEN if re.search(rf"\b{re.escape(kw)}\b", normalized)]
        if forbidden_hits:
            raise NLPSQLValidationError("Unsafe SQL detected.")
        return sql

    @staticmethod
    def _extract_year(text: str) -> str | None:
        match = re.search(r"\b(19|20)\d{2}\b", text)
        if not match:
            return None
        year = int(match.group(0))
        current_year = datetime.now(UTC).year
        if 1900 <= year <= current_year:
            return str(year)
        return None

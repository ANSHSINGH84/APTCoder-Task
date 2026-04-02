# EdTech NLP-to-SQL Backend (Task 1)

This project includes:
- **Task 1**: AI-powered NLP-to-SQL backend service for EdTech data.
- **Task 2**: Python internals, data structures, algorithms, concurrency, and system design solutions under `task2/`.

## Project Structure

```text
project/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── services/
│   │     ├── nlp_to_sql.py
│   │     └── query_executor.py
│   ├── routes/
│   │     ├── query.py
│   │     └── stats.py
│
├── tests/
├── Dockerfile
├── k8s.yaml
├── requirements.txt
└── README.md
```

## Features Implemented

- Database schema:
  - `students(id, name, grade, created_at)`
  - `courses(id, name, category)`
  - `enrollments(id, student_id, course_id, enrolled_at)`
- Auto-seeding:
  - 10 students
  - 5 courses
  - 20 enrollments
- `POST /query`:
  - Input: `{ "question": "..." }`
  - Output: generated SQL, result, execution time
- `GET /stats`:
  - total queries
  - common keywords
  - slowest query
- SQL safety:
  - only single `SELECT` statements allowed
  - blocks destructive keywords (`DROP`, `DELETE`, `UPDATE`, etc.)
- Unit tests for NLP-to-SQL and API endpoints
- Dockerfile and Kubernetes Pod YAML with resource limits

## NLP-to-SQL Approach

This implementation uses a **rule-based NLP parser**:

1. Lowercase and normalize question text.
2. Match known intent patterns (counts, list queries, grouped analytics).
3. Extract values (e.g., year) where relevant.
4. Generate SQL from controlled templates.
5. Validate SQL to allow only safe `SELECT` queries.

This approach is deterministic and safer for an assignment baseline.

## API Usage

### 1) Run locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2) Example query request

```bash
curl -X POST "http://127.0.0.1:8000/query" \
  -H "Content-Type: application/json" \
  -d "{\"question\":\"How many students enrolled in Python courses in 2024?\"}"
```

### 3) Stats request

```bash
curl "http://127.0.0.1:8000/stats"
```

### 4) Swagger docs

- http://127.0.0.1:8000/docs

## Tests

```bash
pytest -q
```

## Docker

Build:

```bash
docker build -t edtech-nlp-sql-api:latest .
```

Run:

```bash
docker run -p 8000:8000 edtech-nlp-sql-api:latest
```

## Kubernetes

Apply Pod manifest:

```bash
kubectl apply -f k8s.yaml
```

## Limitations

- Rule-based NLP has limited language understanding and supports a finite set of query patterns.
- SQLite is used for simplicity; production should use PostgreSQL/MySQL and stronger query governance.
- No auth/rate limiting included in this baseline.

## Task 2 Deliverables

- Theory + design answers: `task2/TASK2.md`
- Python implementations: `task2/solutions.py`

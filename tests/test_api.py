def test_query_endpoint(client):
    response = client.post(
        "/query",
        json={"question": "How many students enrolled in Python courses in 2024?"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "generated_sql" in data
    assert "result" in data
    assert isinstance(data["execution_time_ms"], int)


def test_stats_endpoint(client):
    client.post("/query", json={"question": "How many students enrolled in Python courses in 2024?"})
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_queries" in data
    assert "common_keywords" in data

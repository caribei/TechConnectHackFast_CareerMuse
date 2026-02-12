from webapp.app import app as flask_app


def test_index_and_api_flow():
    client = flask_app.test_client()

    # Index page renders
    r = client.get("/")
    assert r.status_code == 200
    assert b"CareerMuse Demo" in r.data

    # Suggest API
    r = client.get("/api/suggest?role=backend")
    assert r.status_code == 200
    j = r.get_json()
    assert "skills" in j and isinstance(j["skills"], list)

    # Learning path API
    r = client.get("/api/path?skill=Python&level=beginner")
    assert r.status_code == 200
    p = r.get_json()
    assert "steps" in p and isinstance(p["steps"], list)

    # Create a mission
    r = client.get("/api/mission?skill=Docker&difficulty=easy")
    assert r.status_code == 200
    m = r.get_json()
    assert m.get("skill") == "Docker"

    # Record progress and retrieve it
    r = client.post("/api/record", json={"user": "e2e_user", "skill": "Python", "delta": 2, "note": "done"})
    assert r.status_code == 200
    rec = r.get_json()
    assert rec.get("user_id") == "e2e_user"

    r = client.get("/api/progress?user=e2e_user")
    assert r.status_code == 200
    prog = r.get_json()
    assert "Python" in prog and prog["Python"]["score"] >= 2

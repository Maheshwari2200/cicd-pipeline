from app.main import app


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert "version" in res.get_json()


def test_health():
    res = app.test_client().get("/health")
    assert res.get_json() == {"status": "ok"}

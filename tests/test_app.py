from app import create_app


def cliente():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_health_responde_200():
    r = cliente().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_index_muestra_mensaje():
    r = cliente().get("/")
    assert r.status_code == 200
    assert b"DevSecOps" in r.data

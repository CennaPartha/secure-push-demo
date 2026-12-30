from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def login(monkeypatch, variable: str) -> dict:
    monkeypatch.setenv(variable, "test-only")
    return {"Authorization": "Bearer test-only"}


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_company_sees_only_its_own_customers(monkeypatch):
    headers = login(monkeypatch, "NORTH_TOKEN")
    assert [c["id"] for c in client.get("/customers", headers=headers).json()] == [1]


def test_company_cannot_open_another_companys_customer(monkeypatch):
    headers = login(monkeypatch, "NORTH_TOKEN")
    assert client.get("/customers/2", headers=headers).status_code == 404

"""Integration tests for Pulse routes using Starlette TestClient."""

import pytest
from fastapi.testclient import TestClient
from main import app
from database import engine, Base, SessionLocal
from models import CheckIn, Settings


@pytest.fixture(autouse=True)
def setup_db():
    """Create fresh tables before each test, drop after."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


def seed_one_checkin():
    """Quick helper to seed a single check-in."""
    from datetime import date
    db = SessionLocal()
    try:
        db.add(Settings(weekly_goal_km=20.0, dark_mode=False))
        db.add(CheckIn(date=date.today(), distance_km=5.0, duration_min=30, notes="Test run"))
        db.commit()
    finally:
        db.close()


class TestDashboard:
    def test_dashboard_renders(self, client):
        resp = client.get("/")
        assert resp.status_code == 200
        assert "Pulse" in resp.text
        assert "Dashboard" in resp.text

    def test_dashboard_shows_seeded_content(self, client):
        from datetime import date
        db = SessionLocal()
        try:
            db.add(Settings(weekly_goal_km=25.0, dark_mode=False))
            db.add(CheckIn(date=date.today(), distance_km=8.0, duration_min=45, notes="Morning run"))
            db.commit()
        finally:
            db.close()

        resp = client.get("/")
        assert resp.status_code == 200
        assert "8.0 km" in resp.text
        assert "45 min" in resp.text


class TestCheckIn:
    def test_form_renders(self, client):
        resp = client.get("/checkin")
        assert resp.status_code == 200
        assert "Log Your Run" in resp.text

    def test_submit_valid_checkin(self, client):
        from datetime import date
        resp = client.post("/checkin", data={
            "checkin_date": str(date.today()),
            "distance_km": "6.5",
            "duration_min": "35",
            "notes": "Evening jog",
        }, follow_redirects=False)
        # Should redirect to dashboard
        assert resp.status_code == 303
        assert resp.headers["location"] == "/"

    def test_submit_duplicate_date(self, client):
        from datetime import date
        today = str(date.today())
        # First submission
        client.post("/checkin", data={
            "checkin_date": today,
            "distance_km": "5.0",
            "duration_min": "30",
            "notes": "",
        })
        # Duplicate
        resp = client.post("/checkin", data={
            "checkin_date": today,
            "distance_km": "5.0",
            "duration_min": "30",
            "notes": "",
        }, follow_redirects=False)
        assert resp.status_code == 303
        assert resp.headers["location"] == "/"

    def test_submit_invalid_data(self, client):
        resp = client.post("/checkin", data={
            "checkin_date": "bad-date",
            "distance_km": "-5",
            "duration_min": "0",
            "notes": "",
        })
        assert resp.status_code == 422
        assert "valid date" in resp.text.lower() or "valid number" in resp.text.lower() or "greater than 0" in resp.text.lower()

    def test_submit_future_date(self, client):
        from datetime import date, timedelta
        future = str(date.today() + timedelta(days=3))
        resp = client.post("/checkin", data={
            "checkin_date": future,
            "distance_km": "5.0",
            "duration_min": "30",
            "notes": "",
        })
        assert resp.status_code == 422
        assert "future" in resp.text.lower()


class TestHistory:
    def test_history_renders(self, client):
        resp = client.get("/history")
        assert resp.status_code == 200
        assert "History" in resp.text or "All Runs" in resp.text

    def test_history_empty_state(self, client):
        resp = client.get("/history")
        assert resp.status_code == 200
        assert "No runs yet" in resp.text or "streak" in resp.text.lower()


class TestSettings:
    def test_settings_renders(self, client):
        resp = client.get("/settings")
        assert resp.status_code == 200
        assert "Weekly Goal" in resp.text

    def test_update_goal(self, client):
        resp = client.post("/settings", data={
            "weekly_goal_km": "30.0",
        }, follow_redirects=False)
        assert resp.status_code == 303

    def test_reject_negative_goal(self, client):
        resp = client.post("/settings", data={
            "weekly_goal_km": "-5",
        })
        assert resp.status_code == 422
        assert "0 or greater" in resp.text


class TestThemeToggle:
    def test_toggle_redirects(self, client):
        resp = client.get("/toggle-theme", follow_redirects=False)
        assert resp.status_code == 303


class TestHealth:
    def test_health_ok(self, client):
        resp = client.get("/health")
        assert resp.status_code == 200
        assert resp.json() == {"status": "ok"}


class TestSeed:
    def test_seed_redirects(self, client):
        resp = client.get("/seed", follow_redirects=False)
        assert resp.status_code == 303

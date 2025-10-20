from fastapi.testclient import TestClient
from database import app
import routers.events  # ensure routes are registered

client = TestClient(app)

mock_events = [
    {
        "name": "Team Standup",
        "description": "Daily sync",
        "date": "2025-10-21",
        "status": "scheduled",
    },
    {
        "name": "Product Demo",
        "description": "Show new features",
        "date": "2025-10-22",
        "status": "scheduled",
    },
    {
        "name": "DB Migration",
        "description": "Apply schema changes",
        "date": "2025-10-23",
        "status": "pending",
    },
    {
        "name": "Incident Review",
        "description": "Postmortem meeting",
        "date": "2025-10-24",
        "status": "scheduled",
    },
    {
        "name": "Release v1.2",
        "description": "Prod rollout",
        "date": "2025-10-25",
        "status": "planned",
    },
]


def test_seed_events():
    for e in mock_events:
        r = client.post("/events/", json=e)
        assert r.status_code == 200
        body = r.json()
        assert body["id"] is not None
        assert body["name"] == e["name"]
        assert body["description"] == e["description"]
        assert body["date"] == e["date"]
        assert body["status"] == e["status"]

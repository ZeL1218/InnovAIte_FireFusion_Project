import os

# The forecast router requires CACHE_URL during import, while these isolated tests replace the cache-backed service.
os.environ.setdefault("CACHE_URL", "redis://cache:6379/0")

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.internal.services.forecast_service import ForecastService
from app.routers import forecast


FEATURE_COLLECTION = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [144.9631, -37.8136],
            },
            "properties": {
                "risk_factor": 3,
            },
        }
    ],
}


class StubForecastService:
    def __init__(self, payload):
        self.payload = payload

    async def fetch_predictions(self):
        return self.payload


def create_test_client(payload):
    test_app = FastAPI()
    test_app.include_router(forecast.router)
    test_app.dependency_overrides[ForecastService] = (
        lambda: StubForecastService(payload)
    )
    return TestClient(test_app)


def test_get_bushfire_forecast_returns_feature_collection():
    with create_test_client(FEATURE_COLLECTION) as client:
        response = client.get("/api/bushfire-forecast")

    assert response.status_code == 200
    assert response.json() == FEATURE_COLLECTION


def test_get_bushfire_forecast_returns_null_when_no_prediction_exists():
    with create_test_client(None) as client:
        response = client.get("/api/bushfire-forecast")

    assert response.status_code == 200
    assert response.json() is None
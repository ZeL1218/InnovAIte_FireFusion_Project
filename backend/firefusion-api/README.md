# FireFusion API

Bushfire risk forecast API serving GeoJSON predictions over REST and WebSocket.

## Endpoints

`GET /api/bushfire-forecast`

Returns the current forecast as a GeoJSON `FeatureCollection`.

`WebSocket /api/ws`

Persistent connection for real-time forecast pushes. API is push only and no client messages expected. Broadcasts the same `FeatureCollection` payload as the REST endpoint when new predictions are broadcasted.

## Response Schema

Both endpoints use the same GeoJSON payload:

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "Polygon",
        "coordinates": [[[lng, lat], ...]]
      },
      "properties": {
        "risk_factor": 3
      }
    }
  ]
}
```

## WebSocket Lifecycle

| Event | Behaviour |
|---|---|
| Connect | Client registered with connection manager |
| Disconnect | Client removed; no further messages sent |

## Testing

The Fire Risk Map endpoint tests are located in `tests/` and use pytest with FastAPI's `TestClient`. External RabbitMQ and Redis services are isolated through a controlled service dependency.

From the repository root, install the FireFusion API test dependencies:

```bash
cd backend/firefusion-api
python -m pip install -r requirements-test.txt
```

Run the endpoint tests:

```bash
python -m pytest tests -v
```

The GitHub Actions workflow runs these tests for pushes and pull requests targeting `main` or the integration branch, `developer`. Pytest returns exit code `0` when all tests pass. A failed test returns a non-zero exit code, causing the CI step and workflow to fail.

# FastAPI Hello Data API

A minimal FastAPI project exposing simple metrics from a SQLite database.

## Endpoints
- `GET /health` -> service health check
- `GET /stats` -> returns basic metrics from `db.sqlite`

## How to run (local)
```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

## Useful URLs
- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/stats`
- `http://127.0.0.1:8000/docs`

## Example response
```json
{
  "total_rows": 140,
  "delivered_net_revenue": 138326.25,
  "return_cancel_rate_pct": 33.57
}
```
...

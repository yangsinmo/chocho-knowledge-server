# chocho-knowledge-server

Separated repository for ChoCho v4.0 knowledge server.

## Scope (Phase 1)
- Notion/raw file ingestion pipeline skeleton
- Chunk/index/search/context API skeleton
- Ready to connect from `chochoautomation` as external service

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8080
```

## Endpoints
- `GET /health`
- `POST /knowledge/index`
- `POST /knowledge/search`
- `POST /knowledge/context`

## Next implementation order
1. Notion sync worker
2. Parser/chunker
3. Embedding + Qdrant upsert
4. Search + context composition
5. ABAC filters per admin policy

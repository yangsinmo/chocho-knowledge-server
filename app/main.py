from fastapi import FastAPI

from .config import settings
from .models import ContextRequest, ContextResponse, IndexRequest, IndexResponse, SearchRequest, SearchResponse

app = FastAPI(title='ChoCho Knowledge Server', version='0.1.0')


@app.get('/health')
def health() -> dict[str, str]:
    return {'status': 'ok', 'service': settings.app_name, 'env': settings.app_env}


@app.post('/knowledge/search', response_model=SearchResponse)
def knowledge_search(payload: SearchRequest) -> SearchResponse:
    # TODO: wire Qdrant vector search + metadata filters.
    _ = payload
    return SearchResponse(results=[])


@app.post('/knowledge/index', response_model=IndexResponse)
def knowledge_index(payload: IndexRequest) -> IndexResponse:
    # TODO: enqueue indexing pipeline (sync->parse->chunk->embed->upsert).
    return IndexResponse(accepted=True, job_id=f'job_{payload.source_type}_{payload.source_id}')


@app.post('/knowledge/context', response_model=ContextResponse)
def knowledge_context(payload: ContextRequest) -> ContextResponse:
    # TODO: build prompt-ready context from search results.
    _ = payload
    return ContextResponse(context='', sources=[])

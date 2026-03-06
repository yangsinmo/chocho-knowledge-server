from typing import Any

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str
    top_k: int = Field(default=5, ge=1, le=20)
    domain: str | None = None
    project: str | None = None


class SearchItem(BaseModel):
    document_id: str
    title: str
    chunk_id: str
    score: float
    snippet: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class SearchResponse(BaseModel):
    results: list[SearchItem] = Field(default_factory=list)


class IndexRequest(BaseModel):
    source_type: str = Field(description='notion|gcs_file')
    source_id: str = Field(description='notion page id or gcs uri')
    force: bool = False


class IndexResponse(BaseModel):
    accepted: bool
    job_id: str


class ContextRequest(BaseModel):
    query: str
    max_chunks: int = Field(default=6, ge=1, le=20)


class ContextResponse(BaseModel):
    context: str
    sources: list[dict[str, Any]] = Field(default_factory=list)

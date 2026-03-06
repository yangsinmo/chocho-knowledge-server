from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')

    app_name: str = Field(default='chocho-knowledge-server')
    app_env: str = Field(default='dev')
    app_port: int = Field(default=8080)

    notion_token: str = Field(default='')
    qdrant_url: str = Field(default='')
    qdrant_api_key: str = Field(default='')
    embedding_model: str = Field(default='text-embedding-3-small')


settings = Settings()

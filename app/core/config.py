from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "AgentConnect"
    DATABASE_URL: str = "sqlite:///./agentconnect.db"
    OPENAI_API_KEY: str | None = None
    OPENAI_MODEL: str = "gpt-4.1-mini"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    USE_EMBEDDINGS: bool = False
    RELEVANCE_THRESHOLD: float = 0.70
    REVIEW_THRESHOLD: float = 0.45
    SEMANTIC_WEIGHT: float = 0.65
    KEYWORD_WEIGHT: float = 0.25
    CATEGORY_WEIGHT: float = 0.10
    API_KEY_PEPPER: str = "change-this-in-production"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()

from pydantic_settings import SettingsConfigDict, BaseSettings

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # LLM for the streaming Q&A (router/qna.py)
    GROQ_API_KEY: str
    LLM_MODEL: str = "groq:openai/gpt-oss-20b"
    REASONING_EFFORT: str = "low"       # gpt-oss thinks before it answers; "low" = first word sooner


def get_settings() -> Settings:
    return Settings()

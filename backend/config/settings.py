from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:ResolveAI%40123@localhost:5432/resolveai"
    JWT_SECRET: str = "supersecretjwtsecretkeyforresolveai2026"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ENVIRONMENT: str = "development"
    
    # AI Config
    AI_PROVIDER: str = "mock" # options: "mock", "huggingface", "openai"
    AI_MODEL_NAME: str = "default-mock-model"
    AI_CONFIDENCE_THRESHOLD: float = 0.75
    AI_CATEGORIES: str = "Network,Electrical,Plumbing,Infrastructure,Software,Hardware,Security,Cleaning,Other"
    
    # Duplicate Config
    DUPLICATE_WARNING_THRESHOLD: float = 0.85
    DUPLICATE_HIGH_CONFIDENCE: float = 0.95
    MAX_DUPLICATE_RESULTS: int = 5
    AI_EMBEDDING_DIMENSION: int = 768

    # Sentiment / Urgency Config
    URGENCY_LOW_MAX: float = 30.0
    URGENCY_MEDIUM_MAX: float = 60.0
    URGENCY_HIGH_MAX: float = 80.0
    
    # Priority Config
    AI_PRIORITY_LEVELS: str = "P1 - Critical,P2 - High,P3 - Normal,P4 - Low"

    # Recommendation Weights
    REC_WEIGHT_SKILL: float = 0.40
    REC_WEIGHT_WORKLOAD: float = 0.25
    REC_WEIGHT_PRIORITY: float = 0.20
    REC_WEIGHT_AVAILABILITY: float = 0.15

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()

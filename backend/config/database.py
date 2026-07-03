from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from backend.config.settings import settings

# Create engine
engine = create_engine(
    settings.DATABASE_URL,
    # pool_pre_ping is useful to avoid stale DB connection errors in docker setup
    pool_pre_ping=True
)

# Create sessionmaker
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Declarative base
Base = declarative_base()

# DB dependency to yield session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

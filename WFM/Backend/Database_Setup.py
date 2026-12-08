import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base


# Load environment variables from Backend/.env (for local development)
load_dotenv(Path(__file__).resolve().parent / ".env")


# Database configuration
# Railway will provide these values through the backend service Variables.
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "railway")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD")


# Check that required database settings are available
if not DB_HOST:
    raise ValueError("DB_HOST is not set")

if not DB_PASSWORD:
    raise ValueError("DB_PASSWORD is not set")


# Create database connection URL
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=root,
    password=zYVkGbGbaHSvAkuPmvbbrtiCkfAGvHpC,
    host=mysql.railway.internal,
    port=3306,
    database=railway,
)


# Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "connect_timeout": 10
    },
)


# Create database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# Base class for database models
Base = declarative_base()


# Dependency to provide database sessions
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# Create database tables if they do not already exist
def create_tables():
    import Model

    Base.metadata.create_all(bind=engine)

import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load environment variables
load_dotenv()

DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"postgresql+asyncpg://${DB_USERNAME}:${DB_PASSWORD}@${DB_HOST}:${DB_PORT}/${DB_NAME}"

# Create async engine
engine = create_async_engine(DATABASE_URL, echo=True)

# Create local session
async_session = sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False)

# Declarative base (model definition)
Base = declarative_base()

# FastAPI dependencies (session inyection)


async def get_db():
    async with async_session() as session:
        yield session

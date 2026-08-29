from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os


# TiDB Cloud database connection
DATABASE_URL = (
    "mysql+pymysql://KGJtxU5C62414tx.root:"
    "o7KnV5ujZiyTSr5f@"
    "gateway01.us-east-1.prod.aws.tidbcloud.com:4000/test"
)


# SSL certificate
SSL_CA = os.path.join(
    os.path.dirname(__file__),
    "ca.pem"
)


# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={
        "ssl": {
            "ca": SSL_CA
        }
    },
    pool_pre_ping=True
)


# Create database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class for SQLAlchemy models
Base = declarative_base()
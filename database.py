

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b94a2e543ed14b239880e7c40df14b3b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYxNDQ3MjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4YTc5LTkzMDEtNzZlYS1hNGVjLTMxZDM0ZWZlNTY3OSJdfSwicnciOnsibnMiOlsiMDE5ZDhhNzktOTMwMS03NmVhLWE0ZWMtMzFkMzRlZmU1Njc5Il19fSwicmlkIjoiNWNmNWU1NjYtNDRjOS00Mjk0LWJmN2EtMDkwNTNjYWMwNWJhIn0.t4FiZ1LChyVIIAAoKdqU2cRo4DhFDSQ7jlExmnO2hOARaLHJRPKQF41dyHR20buQ-qe9P8hGPMc4S7IHIvX8Ag",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


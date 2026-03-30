

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-39d60466a0c8473d981933e97d979467-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NTEzNjYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZDYyLTgyMDEtNzg0Yi05NjY4LTdjNzVjMTE1NmIyZSJdfSwicnciOnsibnMiOlsiMDE5ZDNkNjItODIwMS03ODRiLTk2NjgtN2M3NWMxMTU2YjJlIl19fSwicmlkIjoiNzc3YzQ3MTktZmZjZi00YzliLWFhMDAtYzQ2ZGZhM2MzN2YxIn0.3s-TaUaZ-HW5RL-sOHpDzS-3dytuPLtOhQk7gYluCLYv223CFp92yrTpkPZtP9bl2p7o4zLl-ajkcjV8zoU0BQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


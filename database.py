

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9e269cf4fef3496eb8c2e2297b666e7b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc4NjM4MDYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmMGYwLWIyMDEtN2JmNC04N2MwLTMyOTJlZjhjZjY5NSJdfSwicnciOnsibnMiOlsiMDE5ZGYwZjAtYjIwMS03YmY0LTg3YzAtMzI5MmVmOGNmNjk1Il19fSwicmlkIjoiZWQ4ODg3NmMtOGE3ZC00NDNjLTkwOWQtYmYzZmQ4NGRhMWY0In0.VosIMyXgPBHR6Edef3Coy_TJf3NAo5tlhzA1a8pg3iJIiujTDwFk2rYQ1VqltyjDl1VFmpFP5xAvFlagziApBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


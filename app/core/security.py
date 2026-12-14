import hashlib, secrets
from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.agent import Agent
from app.core.config import settings

def hash_api_key(raw_key: str) -> str:
    return hashlib.sha256((settings.API_KEY_PEPPER + raw_key).encode()).hexdigest()

def create_api_key() -> str:
    return "ac_" + secrets.token_urlsafe(32)

def get_current_agent(x_api_key: str = Header(..., alias="X-API-Key"),
                      db: Session = Depends(get_db)) -> Agent:
    hashed = hash_api_key(x_api_key)
    agent = db.query(Agent).filter(Agent.api_key_hash == hashed).first()
    if not agent or agent.status != "ACTIVE":
        raise HTTPException(status_code=401, detail="Invalid or inactive API key")
    return agent

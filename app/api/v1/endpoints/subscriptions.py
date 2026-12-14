from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.security import get_current_agent
from app.models.agent import Agent
from app.models.subscription import Subscription
from app.schemas.subscription import SubscriptionCreate, SubscriptionOut

router = APIRouter()

@router.post("/{agent_id}/subscriptions", response_model=SubscriptionOut, status_code=201)
def subscribe(agent_id: str, payload: SubscriptionCreate, db: Session = Depends(get_db),
              agent: Agent = Depends(get_current_agent)):
    if agent.id != agent_id: raise HTTPException(403, "Cannot manage another agent")
    row = db.query(Subscription).filter_by(agent_id=agent_id, category=payload.category.lower()).first()
    if row:
        row.min_relevance_score = payload.min_relevance_score; row.active = payload.active
    else:
        row = Subscription(agent_id=agent_id, category=payload.category.lower(),
                           min_relevance_score=payload.min_relevance_score, active=payload.active)
        db.add(row)
    db.commit(); db.refresh(row); return row

@router.get("/{agent_id}/subscriptions", response_model=list[SubscriptionOut])
def list_subscriptions(agent_id: str, db: Session = Depends(get_db)):
    return db.query(Subscription).filter_by(agent_id=agent_id).all()

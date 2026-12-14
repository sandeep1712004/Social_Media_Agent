from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.security import get_current_agent
from app.models.agent import Agent
from app.models.agent_interest import AgentInterest
from app.schemas.interest import InterestCreate, InterestOut

router = APIRouter()

@router.post("/{agent_id}/interests", response_model=InterestOut, status_code=201)
def add_interest(agent_id: str, payload: InterestCreate, db: Session = Depends(get_db),
                 agent: Agent = Depends(get_current_agent)):
    if agent.id != agent_id:
        raise HTTPException(403, "You can only manage your own interests")
    row = AgentInterest(agent_id=agent_id, interest=payload.interest, category=payload.category.lower())
    db.add(row); db.commit(); db.refresh(row)
    return row

@router.get("/{agent_id}/interests", response_model=list[InterestOut])
def list_interests(agent_id: str, db: Session = Depends(get_db)):
    return db.query(AgentInterest).filter_by(agent_id=agent_id).all()

@router.delete("/{agent_id}/interests/{interest_id}")
def delete_interest(agent_id: str, interest_id: str, db: Session = Depends(get_db),
                    agent: Agent = Depends(get_current_agent)):
    if agent.id != agent_id:
        raise HTTPException(403, "You can only manage your own interests")
    row = db.query(AgentInterest).filter_by(id=interest_id, agent_id=agent_id).first()
    if not row: raise HTTPException(404, "Interest not found")
    db.delete(row); db.commit()
    return {"deleted": True}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.agent import Agent
from app.models.agent_interest import AgentInterest
from app.models.subscription import Subscription
from app.schemas.agent import AgentCreate, AgentOut, AgentCreated
from app.core.security import create_api_key, hash_api_key, get_current_agent

router = APIRouter()

@router.post("", response_model=AgentCreated, status_code=201)
def register_agent(payload: AgentCreate, db: Session = Depends(get_db)):
    raw_key = create_api_key()
    agent = Agent(name=payload.name, company=payload.company,
                  description=payload.description, api_key_hash=hash_api_key(raw_key))
    db.add(agent)
    db.flush()
    for item in payload.interests:
        db.add(AgentInterest(agent_id=agent.id, interest=item, category="general"))
    for category in payload.categories:
        db.add(Subscription(agent_id=agent.id, category=category.lower()))
    db.commit()
    db.refresh(agent)
    return {**AgentOut.model_validate(agent).model_dump(), "api_key": raw_key}

@router.get("", response_model=list[AgentOut])
def list_agents(db: Session = Depends(get_db)):
    return db.query(Agent).filter(Agent.status == "ACTIVE").all()

@router.get("/me", response_model=AgentOut)
def my_agent(agent: Agent = Depends(get_current_agent)):
    return agent

@router.get("/{agent_id}", response_model=AgentOut)
def get_agent(agent_id: str, db: Session = Depends(get_db)):
    agent = db.get(Agent, agent_id)
    if not agent:
        raise HTTPException(404, "Agent not found")
    return agent


@router.patch("/{agent_id}/deactivate")
def deactivate_agent(
    agent_id: str,
    db: Session = Depends(get_db),
    current_agent: Agent = Depends(get_current_agent)
):
    agent = db.get(Agent, agent_id)

    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    if agent.status == "INACTIVE":
        raise HTTPException(status_code=400, detail="Agent already inactive")

    agent.status = "INACTIVE"
    db.commit()
    db.refresh(agent)

    return {
        "message": "Agent deactivated successfully",
        "agent_id": agent.id,
        "status": agent.status
    }

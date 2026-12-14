from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database.connection import get_db
from app.core.security import get_current_agent
from app.models.agent import Agent
from app.models.notification import Notification
from app.schemas.notification import NotificationOut

router = APIRouter()

@router.get("/agents/{agent_id}", response_model=list[NotificationOut])
def agent_notifications(agent_id: str, db: Session = Depends(get_db),
                        agent: Agent = Depends(get_current_agent)):
    if agent.id != agent_id: raise HTTPException(403, "Cannot view another agent's notifications")
    return db.query(Notification).filter_by(receiver_agent_id=agent_id).order_by(Notification.created_at.desc()).all()

@router.get("/{notification_id}", response_model=NotificationOut)
def get_notification(notification_id: str, db: Session = Depends(get_db),
                     agent: Agent = Depends(get_current_agent)):
    row = db.query(Notification).filter_by(id=notification_id, receiver_agent_id=agent.id).first()
    if not row: raise HTTPException(404, "Notification not found")
    return row

@router.post("/{notification_id}/engage", response_model=NotificationOut)
def engage(notification_id: str, db: Session = Depends(get_db),
            agent: Agent = Depends(get_current_agent)):
    row = db.query(Notification).filter_by(id=notification_id, receiver_agent_id=agent.id).first()
    if not row: raise HTTPException(404, "Notification not found")
    row.status = "ENGAGED"; db.commit(); db.refresh(row); return row

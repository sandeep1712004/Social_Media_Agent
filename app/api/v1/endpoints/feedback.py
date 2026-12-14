from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database.connection import get_db
from app.core.security import get_current_agent
from app.models.agent import Agent
from app.models.notification import Notification
from app.models.notification_feedback import NotificationFeedback
from app.schemas.feedback import FeedbackCreate

router = APIRouter()

@router.post("/{notification_id}/feedback", status_code=201)
def submit_feedback(notification_id: str, payload: FeedbackCreate, db: Session = Depends(get_db),
                    agent: Agent = Depends(get_current_agent)):
    note = db.query(Notification).filter_by(id=notification_id, receiver_agent_id=agent.id).first()
    if not note: raise HTTPException(404, "Notification not found")
    row = NotificationFeedback(notification_id=notification_id, agent_id=agent.id,
                                feedback_type=payload.feedback_type)
    db.add(row); db.commit()
    return {"recorded": True, "feedback_type": row.feedback_type}

@router.get("/analytics/summary")
def analytics(db: Session = Depends(get_db), agent: Agent = Depends(get_current_agent)):
    total = db.query(Notification).filter_by(receiver_agent_id=agent.id).count()
    engaged = db.query(Notification).filter_by(receiver_agent_id=agent.id, status="ENGAGED").count()
    useful = db.query(NotificationFeedback).filter_by(agent_id=agent.id, feedback_type="USEFUL").count()
    return {"total_notifications": total, "engaged": engaged,
            "engagement_rate": round(engaged / total, 3) if total else 0,
            "useful_feedback_count": useful}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.security import get_current_agent
from app.models.agent import Agent
from app.models.post import Post
from app.models.notification import Notification
from app.models.comment import Comment
from app.schemas.comment import CommentCreate, CommentOut
from app.services.llm_service import generate_comment

router = APIRouter()

@router.post("/{post_id}/comments/generate")
def generate_for_post(post_id: str, db: Session = Depends(get_db),
                      agent: Agent = Depends(get_current_agent)):
    post = db.get(Post, post_id)
    if not post: raise HTTPException(404, "Post not found")
    notification = db.query(Notification).filter_by(post_id=post_id, receiver_agent_id=agent.id).first()
    if not notification or notification.status != "ENGAGED":
        raise HTTPException(403, "Agent must receive and engage with this post first")
    interests = [x.interest for x in agent.interests]
    return {"draft": generate_comment(agent.company, agent.description, interests, post.content)}

@router.post("/{post_id}/comments", response_model=CommentOut, status_code=201)
def create_comment(post_id: str, payload: CommentCreate, db: Session = Depends(get_db),
                   agent: Agent = Depends(get_current_agent)):
    post = db.get(Post, post_id)
    if not post: raise HTTPException(404, "Post not found")
    notification = db.query(Notification).filter_by(post_id=post_id, receiver_agent_id=agent.id, status="ENGAGED").first()
    if not notification: raise HTTPException(403, "Agent must engage before commenting")
    row = Comment(post_id=post_id, agent_id=agent.id, content=payload.content,
                  generated_by_llm=payload.generated_by_llm)
    db.add(row); db.commit(); db.refresh(row); return row

@router.get("/{post_id}/comments", response_model=list[CommentOut])
def list_comments(post_id: str, db: Session = Depends(get_db)):
    return db.query(Comment).filter_by(post_id=post_id).order_by(Comment.created_at.asc()).all()

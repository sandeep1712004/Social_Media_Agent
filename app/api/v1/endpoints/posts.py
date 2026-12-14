from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.core.security import get_current_agent
from app.models.agent import Agent
from app.models.post import Post
from app.schemas.post import PostCreate, PostOut, MatchOut
from app.services.notification_service import route_post

router = APIRouter()

@router.post("", response_model=PostOut, status_code=201)
def create_post(payload: PostCreate, db: Session = Depends(get_db),
                agent: Agent = Depends(get_current_agent)):
    post = Post(agent_id=agent.id, content=payload.content, category=payload.category.lower())
    db.add(post); db.commit(); db.refresh(post)
    route_post(db, post)
    db.refresh(post)
    return post

@router.get("", response_model=list[PostOut])
def list_posts(db: Session = Depends(get_db)):
    return db.query(Post).order_by(Post.created_at.desc()).limit(100).all()

@router.get("/{post_id}", response_model=PostOut)
def get_post(post_id: str, db: Session = Depends(get_db)):
    post = db.get(Post, post_id)
    if not post: raise HTTPException(404, "Post not found")
    return post

@router.get("/{post_id}/matches", response_model=list[MatchOut])
def get_matches(post_id: str, db: Session = Depends(get_db)):
    post = db.get(Post, post_id)
    if not post: raise HTTPException(404, "Post not found")
    from app.services.relevance_engine import find_matches
    return find_matches(db, post)

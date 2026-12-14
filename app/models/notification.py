import uuid
from sqlalchemy import String, Float, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from app.database.connection import Base

class Notification(Base):
    __tablename__ = "notifications"
    __table_args__ = (UniqueConstraint("post_id", "receiver_agent_id", name="uq_post_receiver"),)
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    post_id: Mapped[str] = mapped_column(ForeignKey("posts.id", ondelete="CASCADE"), index=True)
    receiver_agent_id: Mapped[str] = mapped_column(ForeignKey("agents.id", ondelete="CASCADE"), index=True)
    relevance_score: Mapped[float] = mapped_column(Float, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="PENDING")
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())
    read_at: Mapped[object | None] = mapped_column(DateTime(timezone=True), nullable=True)

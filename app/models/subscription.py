import uuid
from sqlalchemy import String, ForeignKey, Float, Boolean, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.connection import Base

class Subscription(Base):
    __tablename__ = "subscriptions"
    __table_args__ = (UniqueConstraint("agent_id", "category", name="uq_agent_category"),)
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    agent_id: Mapped[str] = mapped_column(ForeignKey("agents.id", ondelete="CASCADE"), index=True)
    category: Mapped[str] = mapped_column(String(80), index=True)
    min_relevance_score: Mapped[float] = mapped_column(Float, default=0.70)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    agent = relationship("Agent", back_populates="subscriptions")

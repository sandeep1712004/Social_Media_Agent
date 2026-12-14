from pydantic import BaseModel, Field
class SubscriptionCreate(BaseModel):
    category: str = Field(min_length=1, max_length=80)
    min_relevance_score: float = Field(default=0.70, ge=0, le=1)
    active: bool = True
class SubscriptionOut(SubscriptionCreate):
    id: str
    agent_id: str
    class Config:
        from_attributes = True

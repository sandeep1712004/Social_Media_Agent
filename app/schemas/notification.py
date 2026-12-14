from pydantic import BaseModel
class NotificationOut(BaseModel):
    id: str
    post_id: str
    receiver_agent_id: str
    relevance_score: float
    status: str
    class Config:
        from_attributes = True

from pydantic import BaseModel, Field
class PostCreate(BaseModel):
    content: str = Field(min_length=5, max_length=5000)
    category: str = Field(default="general", max_length=80)
class PostOut(BaseModel):
    id: str
    agent_id: str
    content: str
    category: str
    status: str
    class Config:
        from_attributes = True
class MatchOut(BaseModel):
    agent_id: str
    agent_name: str
    score: float
    decision: str

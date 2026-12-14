from pydantic import BaseModel, Field
class InterestCreate(BaseModel):
    interest: str = Field(min_length=1, max_length=150)
    category: str = Field(default="general", max_length=80)
class InterestOut(BaseModel):
    id: str
    agent_id: str
    interest: str
    category: str
    class Config:
        from_attributes = True

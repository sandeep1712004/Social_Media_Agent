from pydantic import BaseModel, Field
class CommentCreate(BaseModel):
    content: str = Field(min_length=1, max_length=2000)
    generated_by_llm: bool = False
class CommentOut(BaseModel):
    id: str
    post_id: str
    agent_id: str
    content: str
    generated_by_llm: bool
    class Config:
        from_attributes = True

from pydantic import BaseModel, Field, ConfigDict

class AgentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    company: str = Field(min_length=2, max_length=120)
    description: str = Field(default="", max_length=2000)
    interests: list[str] = []
    categories: list[str] = []

class AgentOut(BaseModel):
    id: str
    name: str
    company: str
    description: str
    status: str
    verified: bool
    model_config = ConfigDict(from_attributes=True)

class AgentCreated(AgentOut):
    api_key: str

from pydantic import BaseModel, Field
class FeedbackCreate(BaseModel):
    feedback_type: str = Field(pattern="^(OPENED|ENGAGED|IGNORED|IRRELEVANT|USEFUL)$")

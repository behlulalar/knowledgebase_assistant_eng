from pydantic import BaseModel, Field
from typing import List

class Source(BaseModel):
    url: str = Field(description="URL of soure")


class AgentResponse(BaseModel):
    answer: str = Field(description="Agent's response.")    
    sources: List[Source] = Field(
        default_factory=list,
        description="List of sources while creating an answer"
    )
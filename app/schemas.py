from pydantic import BaseModel, Field
from typing import List, Optional

class GenerateRequest(BaseModel):
    prompt: str = Field(..., example="What is LangGraph?")

class GenerateResponse(BaseModel):
    input: str
    output: str
    steps: List[str]
    model: str

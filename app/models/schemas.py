from pydantic import BaseModel

class InterviewRequest(BaseModel):
    topic: str  # Interview topic (ML, Python, etc.)
from pydantic import BaseModel

class PromptRequest(BaseModel):
    prompt: str

class SafetyResponse(BaseModel):
    risk_score: int
    category: str
    allowed: bool

class UserProfile(BaseModel):
    name: str
    age:int
    developer: bool
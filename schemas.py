from pydantic import BaseModel
from typing import List, Dict, Any, Optional

# This is the 'Passport' for a Lesson
class LessonSchema(BaseModel):
    id: str
    title: str
    world: str
    xp_reward: int
    
    # This dictionary will hold your instructions, dataset, and chart types
    content_json: Dict[str, Any] 
    
    # These help the frontend set up the code editor
    initial_code: str
    target_value: float
    
    class Config:
        from_attributes = True

# We also need a schema for when the user SENDS their answer back
class SubmissionSchema(BaseModel):
    user_id: str
    lesson_id: str
    user_answer: float
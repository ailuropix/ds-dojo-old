from sqlalchemy import Column, String, Integer, Float, JSON, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# 1. The Lesson Blueprint
class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(String, primary_key=True, index=True) # e.g., 'stats-01'
    title = Column(String)                           # e.g., 'The Mean'
    world = Column(String)                           # e.g., 'Data Realm'
    difficulty_b = Column(Float)                     # The IRT Difficulty
    xp_reward = Column(Integer, default=100)
    
    # This stores the instructions, dataset, and target answer
    content_json = Column(JSON) 

# 2. The User Blueprint
class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True) # This will come from Auth0
    username = Column(String, unique=True)
    class_type = Column(String)                      # Analyst, Engineer, etc.
    total_xp = Column(Integer, default=0)
    irt_theta = Column(Float, default=0.0)           # Their ability score

# 3. The Progress Link (The 'Bridge')
class UserProgress(Base):
    __tablename__ = "user_progress"

    # We link the user and the lesson together
    user_id = Column(String, ForeignKey("users.id"), primary_key=True)
    lesson_id = Column(String, ForeignKey("lessons.id"), primary_key=True)
    status = Column(String, default="locked")        # locked, unlocked, completed
    attempts = Column(Integer, default=0)
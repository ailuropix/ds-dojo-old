from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Import your local files
import models
import schemas
from database import engine, get_db

# 1. Create the Database Tables
# This tells PostgreSQL to build the 'shelves' we defined in models.py
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Data Science Dojo API")

# --- ENDPOINTS ---

@app.get("/")
def read_root():
    return {"message": "Welcome to the Data Science Dojo Backend!"}

# 2. Get a Specific Lesson
# This is what your frontend partner calls to show the 'Descriptive Statistics' page
@app.get("/lesson/{lesson_id}", response_model=schemas.LessonSchema)
def get_lesson(lesson_id: str, db: Session = Depends(get_db)):
    lesson = db.query(models.Lesson).filter(models.Lesson.id == lesson_id).first()
    
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found in the Dojo")
    
    return lesson

# 3. Submit a Lesson Answer
# This is where the 'Workflow' happens. The frontend sends the user's result here.
@app.post("/submit")
def submit_answer(submission: schemas.SubmissionSchema, db: Session = Depends(get_db)):
    # Find the lesson to get the 'target_value'
    lesson = db.query(models.Lesson).filter(models.Lesson.id == submission.lesson_id).first()
    
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    # Check if the user's answer is correct
    is_correct = submission.user_answer == lesson.content_json.get("target")
    
    if is_correct:
        # Update the User's Progress (Simplified for Day 5)
        # In a real build, we would update the XP and Unlock the next node here.
        return {
            "status": "success",
            "message": f"Correct! You've mastered {lesson.title}.",
            "xp_earned": lesson.xp_reward
        }
    else:
        return {
            "status": "retry",
            "message": "Not quite. Try calculating the mean again!"
        }

# 4. Get the Skill Tree / Map
# This sends the list of lessons to the D3.js frontend
@app.get("/map", response_model=List[schemas.LessonSchema])
def get_map(db: Session = Depends(get_db)):
    all_lessons = db.query(models.Lesson).all()
    return all_lessons
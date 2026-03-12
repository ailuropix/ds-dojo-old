from database import SessionLocal
import models

def seed_data():
    db = SessionLocal()
    
    # Check if the lesson already exists so we don't double-add it
    existing_lesson = db.query(models.Lesson).filter(models.Lesson.id == "stats-01").first()
    
    if not existing_lesson:
        new_lesson = models.Lesson(
            id="stats-01",
            title="Descriptive Statistics: The Mean",
            world="The Data Realm",
            difficulty_b=-1.5,
            xp_reward=100,
            content_json={
                "instructions": "Calculate the average of the dataset: [10, 20, 30, 40, 50]",
                "dataset": [10, 20, 30, 40, 50],
                "target": 30.0
            }
        )
        db.add(new_lesson)
        db.commit()
        print("✅ Success! 'Descriptive Statistics' has been added to the Dojo.")
    else:
        print("ℹ️ Lesson already exists in the database.")
    
    db.close()

if __name__ == "__main__":
    seed_data()
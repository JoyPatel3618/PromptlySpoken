from fastapi import APIRouter
from app.db.database import SessionLocal
from app.models.session import Session

router = APIRouter()

@router.get("/test-db")
def test_db():
    db = SessionLocal()
    new_session = Session(
        user_id=1,
        transcript="Test Transcript",
        ai_feedback="Test feedback",
        scenario="debate",
        clarity_score=7.5,
        confidence_score=8.0,
        overall_score=7.8,
        filler_word_count=3,
        speaking_speed_wpm=120.0
    )
    db.add(new_session)
    db.commit()
    db.close()

    return {"message" : "Inserted Successfully"}
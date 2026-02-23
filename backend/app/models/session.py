from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from sqlalchemy.sql import func
from app.db.database import Base

class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    transcript = Column(Text, nullable=False)
    ai_feedback = Column(Text, nullable=True)
    scenario = Column(String(100), nullable=False)
    clarity_score = Column(Float, nullable=True)
    confidence_score = Column(Float, nullable=True)
    overall_score = Column(Float, nullable=True)
    filler_word_count = Column(Integer, nullable=True)
    speaking_speed_wpm = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
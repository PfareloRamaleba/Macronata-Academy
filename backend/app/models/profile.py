from sqlalchemy import Column, String, Boolean, Text, ForeignKey, Float
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.orm import relationship
from app.core.database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False)
    
    # Common Info
    bio = Column(Text, nullable=True)
    avatar_url = Column(String, nullable=True)
    
    # Learner Specifics
    current_grade = Column(String, nullable=True) # e.g. "Grade 10"
    
    # Tutor Specifics
    is_verified = Column(Boolean, default=False)
    hourly_rate = Column(Float, default=150.00) # Base negotiation rate
    subjects = Column(Text, nullable=True) # Simple list of subjects for now
    
    # Relationships
    user = relationship("User", back_populates="profile")
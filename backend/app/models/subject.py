from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.core.database import Base

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String, nullable=False) # e.g. "Mathematics"
    grade_level = Column(String, nullable=False) # e.g. "Grade 12"
    province = Column(String, nullable=True) # e.g. "Gauteng" (Optional, if specific)
    syllabus_code = Column(String, nullable=True) # e.g. "CAPS-MATH-12"
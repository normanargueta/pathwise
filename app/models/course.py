from sqlalchemy import Column, Integer, String, Text
from app.core.database import Base

class Course(Base):
  __tablename__ = 'courses'

  id = Column(Integer, primary_key=True, index=True)
  title = Column(String(100), nullable=False)
  description = Column(Text, nullable=False)

from sqlalchemy import Column, String, Text
from db.db import Base
import uuid

class FAQ(Base):
    __tablename__ = "faq"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    question = Column(Text)
    answer = Column(Text)
    
    

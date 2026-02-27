from sqlalchemy import Column, String, Text
from sqlalchemy.dialects.postgresql import JSON
from db.db import Base
import uuid

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    phone = Column(String)
    complaint_text = Column(Text)
    extracted_entities = Column(Text)
    extracted_entities = Column(JSON)
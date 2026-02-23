from sqlalchemy import Column, String
from db.db import Base
import uuid

class PhoneNumber(Base):
    __tablename__ = "phone_number"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String, index=True)
    phone = Column(String)
    otp = Column(String)
    is_verified = Column(String, default="false")
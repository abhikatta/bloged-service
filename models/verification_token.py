import uuid

from sqlalchemy import Column, String, DateTime, UniqueConstraint

from core.database import Base


class VerificationToken(Base):
    __tablename__ = "verification_tokens"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    identifier = Column(String, nullable=False)
    token = Column(String, nullable=False)
    expires = Column(DateTime, nullable=False)

    __table_args__ = (
        UniqueConstraint("identifier", "token", name="uq_identifier_token"),
    )

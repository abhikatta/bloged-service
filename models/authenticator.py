from sqlalchemy import Column, String, Integer, Boolean, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from core.database import Base


class Authenticator(Base):
    __tablename__ = "authenticators"

    credential_id = Column(String, primary_key=True)
    user_id = Column(String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    provider_account_id = Column(String, nullable=False)
    credential_public_key = Column(String, nullable=False)
    counter = Column(Integer, nullable=False)
    credential_device_type = Column(String, nullable=False)
    credential_backed_up = Column(Boolean, nullable=False)
    transports = Column(String, nullable=True)

    # relationships
    user = relationship("User", back_populates="authenticators")

    __table_args__ = (
        UniqueConstraint("user_id", "credential_id", name="uq_user_credential"),
    )

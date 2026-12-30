from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class DocumentAccessGrant(Base):
    __tablename__ = "document_access_grants"
    __table_args__ = {"schema": "nvt_dev"}
    document_id: Mapped[str] = mapped_column(
        Text, ForeignKey("nvt_dev.documents.id", ondelete="CASCADE"), primary_key=True
    )
    user_id: Mapped[str] = mapped_column(
        Text, ForeignKey("nvt_dev.users.id", ondelete="CASCADE"), primary_key=True
    )

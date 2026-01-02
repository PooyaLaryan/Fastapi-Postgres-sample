from sqlalchemy import (
    Table,
    Column,
    BigInteger,
    Text,
    Boolean,
    TIMESTAMP,
    func
)

from .metadata import metadata

trained_image = Table(
    "trained_image",
    metadata,
    Column("id", BigInteger, primary_key=True),
    Column("image_name", Text, nullable=False),
    Column("is_active", Boolean, server_default="true"),
    Column("created_at", TIMESTAMP(timezone=True), server_default=func.now())
)
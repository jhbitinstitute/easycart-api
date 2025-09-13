from sqlalchemy import String, Integer
from sqlalchemy.orm import mapped_column
from openapi_server.config.db import Base

class Item(Base):
    __tablename__ = "items"
    __table_args__ = {"schema": "easycart"}

    id = mapped_column(Integer, primary_key=True, index=True)
    name = mapped_column(String(200), nullable=False, unique=True)
    description = mapped_column(String, nullable=True)
    item_type = mapped_column(String, nullable=True)
    flavor = mapped_column(String, nullable=True)
from sqlalchemy import Column, Integer, String, Float

from app.database.database import Base


class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    customer = Column(String, nullable=False)

    product = Column(String, nullable=False)

    quantity = Column(Integer, nullable=False)

    amount = Column(Float, nullable=False)
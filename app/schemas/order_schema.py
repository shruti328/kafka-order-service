from pydantic import BaseModel


class OrderCreate(BaseModel):
    customer: str
    product: str
    quantity: int
    amount: float


class OrderResponse(OrderCreate):
    id: int

    class Config:
        from_attributes = True
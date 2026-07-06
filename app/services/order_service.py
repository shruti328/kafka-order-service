from sqlalchemy.orm import Session
from app.kafka.producer import publish
from app.kafka.topics import ORDER_CREATED_TOPIC
from app.models.order_model import Order
from app.schemas.order_schema import OrderCreate


class OrderService:

    @staticmethod
    def create_order(
        db: Session,
        order: OrderCreate
    ):

        db_order = Order(
            customer=order.customer,
            product=order.product,
            quantity=order.quantity,
            amount=order.amount
        )

        db.add(db_order)

        db.commit()

        db.refresh(db_order)

        event = {
        "event": "order_created",
        "order_id": db_order.id,
        "customer": db_order.customer,
        "product": db_order.product,
        "quantity": db_order.quantity,
        "amount": db_order.amount
        }
        publish(ORDER_CREATED_TOPIC,event)

        return db_order
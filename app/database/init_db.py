from app.database.database import Base, engine

from app.models.order_model import Order

Base.metadata.create_all(bind=engine)

print("✅ Database initialized")
from fastapi import FastAPI

from app.api.order_routes import router
from app.kafka.admin import create_topics

app = FastAPI(
    title="Kafka Order Service"
)

@app.on_event("startup")
def startup():

    create_topics()

app.include_router(router)
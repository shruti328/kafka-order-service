from dotenv import load_dotenv
import os

load_dotenv()

class Settings:

    APP_NAME = os.getenv("APP_NAME")

    BOOTSTRAP_SERVER = os.getenv("BOOTSTRAP_SERVER")

    ORDER_TOPIC = os.getenv("ORDER_TOPIC")

    DATABASE_URL = os.getenv("DATABASE_URL")

settings = Settings()
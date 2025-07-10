from celery import Celery
import os
from dotenv import load_dotenv

load_dotenv()

CELERY_BROKER = os.getenv('REDIS_URL')
CELERY_BACKEND = os.getenv('REDIS_URL')

celery_app = Celery(
    'ticketing_tasks',
    broker=CELERY_BROKER,
    backend=CELERY_BACKEND,
)

celery_app.conf.timezone = 'UTC'
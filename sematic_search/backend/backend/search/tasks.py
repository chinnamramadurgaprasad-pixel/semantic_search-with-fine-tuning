# backend/search/tasks.py

from celery import shared_task
from .services.embedding_service import EmbeddingService

@shared_task
def generate_embedding_task(text):
    embed = EmbeddingService()
    return embed.encode(text)
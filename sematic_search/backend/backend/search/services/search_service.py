from search.models import Document
from .embedding_service import EmbeddingService

class SearchService:
    def __init__(self):
        self.embed = EmbeddingService()

    def search(self, query):
        query_vec = self.embed.encode(query)

        results = []

        for doc in Document.objects.all():
            score = self.embed.cosine_similarity(query_vec, doc.embedding)
            results.append((doc, score))

        results.sort(key=lambda x: x[1], reverse=True)

        return [
            {
                "id": d.id,
                "title": d.title,
                "content": d.content,
                "score": score
            }
            for d, score in results[:5]
        ]
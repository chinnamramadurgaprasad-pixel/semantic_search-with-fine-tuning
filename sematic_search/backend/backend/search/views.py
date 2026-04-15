from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Document
from .services.embedding_service import EmbeddingService
from .services.search_service import SearchService


# CREATE DOCUMENT
class DocumentCreate(APIView):
    def post(self, request):
        query = request.data.get("q")
        content = request.data.get("content")

        if not query or not content:
            return Response(
                {"error": "title and content are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        embed = EmbeddingService()
        embedding = embed.encode(content)   # ✅ FIX

        doc = Document.objects.create(
            title=query,
            content=content,
            embedding=embedding
        )

        return Response({"id": doc.id}, status=status.HTTP_201_CREATED)


# LIST DOCUMENTS
class DocumentList(APIView):
    def get(self, request):
        docs = Document.objects.all().values(
            "id", "title", "content", "created_at"
        )
        return Response(list(docs))


# UPDATE DOCUMENT
class DocumentUpdate(APIView):
    def put(self, request, pk):
        try:
            doc = Document.objects.get(pk=pk)
        except Document.DoesNotExist:
            return Response(
                {"error": "Document not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        title = request.data.get("title", doc.title)
        content = request.data.get("content", doc.content)

        embed = EmbeddingService()
        embedding = embed.encode(content)   # ✅ regenerate embedding

        doc.title = title
        doc.content = content
        doc.embedding = embedding
        doc.save()

        return Response({"message": "updated"})


# DELETE DOCUMENT
class DocumentDelete(APIView):
    def delete(self, request, pk):
        deleted, _ = Document.objects.filter(pk=pk).delete()

        if deleted == 0:
            return Response(
                {"error": "Document not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response({"message": "deleted"})


# SEARCH
class SearchView(APIView):
    def get(self, request):
        query = request.GET.get("q")

        # ✅ Handle missing query
        if not query:
            return Response(
                {"error": "Query parameter 'q' is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        search = SearchService()
        results = search.search(query)

        return Response(results, status=status.HTTP_200_OK)
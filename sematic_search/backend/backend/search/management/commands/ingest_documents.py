import json
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from django.db import transaction
from search.models import Document
from search.services.embedding_service import EmbeddingService

class Command(BaseCommand):
    help = "Load documents from JSON file into database"
    def handle(self, *args, **kwargs):
        self.stdout.write("🚀 Starting document ingestion...")
        # ✅ Initialize embedding service safely
        try:
            embed = EmbeddingService()
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ Embedding error: {e}"))
            return
        # ✅ Build absolute path
        file_path = os.path.join(settings.BASE_DIR, "data", "sample_documents.json")
        self.stdout.write(f"📂 Loading file from: {file_path}")
        # ✅ Check file exists
        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR("❌ JSON file not found"))
            return
        # ✅ Load JSON safely
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ JSON read error: {e}"))
            return

        if not isinstance(data, list):
            self.stdout.write(self.style.ERROR("❌ JSON must be a list of objects"))
            return

        inserted = 0
        updated = 0
        skipped = 0

        documents_to_create = []

        # ✅ Use transaction for safety
        with transaction.atomic():

            for item in data:
                title = item.get("title")
                content = item.get("content")

                if not title or not content:
                    skipped += 1
                    continue

                # ✅ Check duplicate (by title)
                existing = Document.objects.filter(title=title).first()

                try:
                    embedding = embed.encode(content)
                except Exception as e:
                    self.stdout.write(self.style.WARNING(
                        f"⚠️ Embedding failed for '{title}': {e}"
                    ))
                    skipped += 1
                    continue

                if existing:
                    # ✅ Update existing record
                    existing.content = content
                    existing.embedding = embedding
                    existing.save()
                    updated += 1
                else:
                    # ✅ Prepare new document
                    documents_to_create.append(
                        Document(
                            title=title,
                            content=content,
                            embedding=embedding
                        )
                    )
                    inserted += 1

        # ✅ Bulk insert (faster)
        if documents_to_create:
            Document.objects.bulk_create(documents_to_create)

        # ✅ Final summary
        self.stdout.write(self.style.SUCCESS("🎉 Ingestion completed!"))
        self.stdout.write(f"✅ Inserted: {inserted}")
        self.stdout.write(f"🔄 Updated: {updated}")
        self.stdout.write(f"⚠️ Skipped: {skipped}")
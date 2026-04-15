from django.db import models

class Document(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()

    # stores embedding vector
    embedding = models.JSONField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
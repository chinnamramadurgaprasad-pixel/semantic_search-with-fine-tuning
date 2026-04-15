from django.urls import path
from .views import (
    DocumentCreate,
    DocumentList,
    DocumentUpdate,
    DocumentDelete,
    SearchView
)

urlpatterns = [
    path("documents/", DocumentList.as_view()),
    path("create/", DocumentCreate.as_view()),
    path("documents/<int:pk>/update/", DocumentUpdate.as_view()),
    path("documents/<int:pk>/delete/", DocumentDelete.as_view()),
    path("search/", SearchView.as_view()),
]
from django.urls import path
from . import views

urlpatterns = [
    path("", views.DocumentListView.as_view(), name="document_list"),
    path("upload/", views.DocumentUploadView.as_view(), name="upload_document"),
    # path("download/<int:pk>/", views.download_document, name="download_document"),
    path("delete/<int:pk>/", views.delete_document, name="delete_document"),
]

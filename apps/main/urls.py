from django.urls import path

from .views import ckeditor_upload

urlpatterns = [path("upload/", ckeditor_upload, name="ckeditor_upload")]

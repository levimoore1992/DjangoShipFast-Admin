from django.contrib.contenttypes.models import ContentType
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import MediaLibrary


@csrf_exempt
def ckeditor_upload(request):
    """Custom view for django ckeditor 5 to save the image by default as a media library image"""
    if request.method == "POST" and request.FILES.get("upload"):
        uploaded_file = request.FILES["upload"]

        # Create a new MediaLibrary instance
        media = MediaLibrary(
            file=uploaded_file,
            content_type=ContentType.objects.get_for_model(MediaLibrary),
            object_id=0,
        )
        media.save()

        # Prepare the response
        url = media.file.url
        return JsonResponse(
            {"url": url, "uploaded": "1", "fileName": uploaded_file.name}
        )

    return JsonResponse({"error": {"message": "Invalid request"}}, status=400)

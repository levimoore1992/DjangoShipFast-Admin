from django.conf import settings
from django.contrib import admin
from django.urls import path, include

from apps.main.views import ckeditor_upload
from django.http import JsonResponse
from django.contrib.auth.decorators import login_not_required
from django.views.decorators.http import require_safe


@login_not_required
@require_safe
def health(request):
    """Return the server liveness status without requiring authentication."""
    return JsonResponse({"status": "ok"})


def not_found(request, exception):
    """Return a JSON response for unknown routes."""
    return JsonResponse({"detail": "Not found"}, status=404)


def server_error(request):
    """Return a generic JSON response without exposing internal errors."""
    return JsonResponse({"detail": "Internal server error"}, status=500)


urlpatterns = [
    path("admin/", admin.site.urls),
    path("upload/", ckeditor_upload, name="ckeditor_upload"),
    path("accounts/", include("allauth.urls")),
    path("payments/", include("apps.payments.urls")),
    path("users/", include("apps.users.urls")),
    path("", health, name="home"),
    path("api/health/", health, name="api-health"),
]

# error handlers
if not settings.DEBUG:
    handler404 = not_found
    handler500 = server_error

# Dynamically load debug-only URLs without static import
if settings.DEBUG:
    import importlib

    try:
        debug_toolbar = importlib.import_module("debug_toolbar")
        urls_debug = importlib.import_module("core.debug.urls")
        urlpatterns += urls_debug.urlpatterns
    except Exception:  # pylint: disable=broad-except
        pass

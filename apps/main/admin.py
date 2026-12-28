from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from .forms import NotificationAdminForm
from .models import (
    Notification,
    Report,
    MediaLibrary,
)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """
    The Admin View for the Notification Model.
    """

    form = NotificationAdminForm
    list_display = ("user", "message", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("user", "message")
    list_per_page = 25


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    """
    The Admin View for the Report Model, including a link to the referenced object in the admin.
    """

    readonly_fields = ["content_object_link"]
    list_display = ["reporter", "content_object_link", "created"]
    list_filter = ["content_type"]
    sortable_by = ["created"]

    def content_object_link(self, obj):
        """
        Returns an HTML link to the admin page for the content_object, if it exists.

        Args:
            obj: The Report instance.

        Returns:
            SafeString: An HTML string that represents a link to the content_object's admin page.
        """
        content_object = obj.content_object
        if not content_object:
            return "Object does not exist"

        # Get the admin URL for the content_object
        app_label = content_object._meta.app_label
        model_name = content_object._meta.model_name
        view_name = f"admin:{app_label}_{model_name}_change"
        link_url = reverse(view_name, args=[content_object.pk])

        return format_html('<a href="{}">{}</a>', link_url, str(content_object))

    content_object_link.short_description = "Object Link"


@admin.register(MediaLibrary)
class MediaLibraryAdmin(admin.ModelAdmin):
    """The admin view for the media library"""

    list_display = ["id", "file", "content_type", "created"]
    list_filter = ["content_type", "created"]
    search_fields = ["file"]

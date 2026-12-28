from django_ckeditor_5.widgets import CKEditor5Widget as CKEditorWidget
from django import forms


from .models import Notification


class NotificationAdminForm(forms.ModelForm):
    """
    The form for the Notification Model specifically in the admin.
    """

    link = forms.URLField(assume_scheme="https")

    class Meta:
        model = Notification
        fields = "__all__"
        widgets = {
            "message": CKEditorWidget(),
        }

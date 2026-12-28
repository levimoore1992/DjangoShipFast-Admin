from django_ckeditor_5.widgets import CKEditor5Widget as CKEditorWidget
from django import forms


from .consts import ContactStatus
from .models import (
    Notification,
    Contact,
)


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


class ContactAdminForm(forms.ModelForm):
    """The form for the Contact Us model specifically in the admin."""

    status = forms.ChoiceField(choices=ContactStatus.choices())

    class Meta:
        model = Contact
        fields = "__all__"

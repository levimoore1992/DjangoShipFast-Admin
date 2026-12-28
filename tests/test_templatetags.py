from django.test import SimpleTestCase

from apps.main.consts import ContactStatus
from apps.main.templatetags.custom_filters import contact_status_choices, underscorize


class AdminTemplateTagsTest(SimpleTestCase):
    """Test the custom contact admin template helpers."""

    def test_underscorize(self):
        """Convert spaces into underscores."""
        self.assertEqual(underscorize("In Progress"), "In_Progress")

    def test_contact_status_choices(self):
        """Expose all contact status choices."""
        self.assertEqual(contact_status_choices(), ContactStatus.choices())

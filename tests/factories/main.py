import factory
from django.contrib.contenttypes.models import ContentType
from django.utils import timezone

from apps.main.consts import ContactStatus
from apps.main.models import Notification, Contact
from tests.factories.dummy import DummyFactory
from tests.factories.users import UserFactory
from tests.test_app.models import Dummy


class ContentTypeFactory(factory.django.DjangoModelFactory):
    """
    Factory for creating instances of the ContentType model for testing.
    """

    class Meta:
        model = ContentType

    app_label = factory.Faker("word")
    model = factory.Faker("word")


class NotificationFactory(factory.django.DjangoModelFactory):
    """
    A factory for creating notifications
    """

    class Meta:
        model = Notification

    user = factory.SubFactory(UserFactory)
    title = factory.Faker("sentence")
    message = factory.Faker("paragraph")
    link = factory.Faker("url")
    is_read = False
    type = "info"


class ContactFactory(factory.django.DjangoModelFactory):
    """
    Factory for creating instances of the Contact model for testing.
    """

    class Meta:
        model = Contact

    name = factory.Faker("name")
    email = factory.Faker("email")
    subject = factory.Faker("sentence", nb_words=4)
    message = factory.Faker("text")
    contact_date = factory.LazyFunction(timezone.now)
    status = ContactStatus.PENDING.value
    type = factory.Faker("word")
    admin_notes = factory.Faker("text")


class ReportFactory(factory.django.DjangoModelFactory):
    """
    Factory for creating instances of the Report model for testing.
    """

    class Meta:
        model = "main.Report"

    content_type = factory.SubFactory(ContentTypeFactory)
    object_id = factory.Sequence(lambda n: n)
    reporter = factory.SubFactory(UserFactory)
    reason = factory.Faker("paragraph")


class MediaLibraryFactory(factory.django.DjangoModelFactory):
    """
    Factory for the MediaLibrary model.
    """

    class Meta:
        model = "main.MediaLibrary"

    file = factory.django.ImageField(filename="test_image.jpg")
    content_type = factory.LazyAttribute(
        lambda o: ContentType.objects.get_for_model(Dummy)
    )
    object_id = factory.SelfAttribute("content_object.pk")
    content_object = factory.SubFactory(DummyFactory)

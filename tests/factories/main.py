import factory
from django.contrib.contenttypes.models import ContentType



class ContentTypeFactory(factory.django.DjangoModelFactory):
    """
    Factory for creating instances of the ContentType model for testing.
    """

    class Meta:
        model = ContentType

    app_label = factory.Faker("word")
    model = factory.Faker("word")

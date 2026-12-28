from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("main", "0004_remove_public_content_models")]

    operations = [migrations.DeleteModel(name="Contact")]

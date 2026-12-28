from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("main", "0005_delete_contact")]

    operations = [
        migrations.DeleteModel(name="Notification"),
        migrations.DeleteModel(name="Report"),
        migrations.DeleteModel(name="MediaLibrary"),
    ]

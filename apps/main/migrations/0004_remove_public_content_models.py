from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("main", "0003_delete_comment")]

    operations = [
        migrations.DeleteModel(name="TermsAndConditions"),
        migrations.DeleteModel(name="PrivacyPolicy"),
        migrations.DeleteModel(name="FAQ"),
        migrations.DeleteModel(name="SocialMediaLink"),
    ]

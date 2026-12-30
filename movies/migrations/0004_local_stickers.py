from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("movies", "0003_review_replies_and_likes")]

    operations = [
        migrations.AlterField(
            model_name="review",
            name="sticker_url",
            field=models.CharField(max_length=500, blank=True),
        ),
    ]

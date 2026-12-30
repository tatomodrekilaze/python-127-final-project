from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("movies", "0004_local_stickers")]

    operations = [
        migrations.AddField(
            model_name="movie",
            name="cover",
            field=models.CharField(blank=True, max_length=180),
        ),
        migrations.AddField(
            model_name="movie",
            name="featured",
            field=models.BooleanField(default=False),
        ),
        migrations.RenameField(
            model_name="review",
            old_name="sticker_url",
            new_name="sticker",
        ),
    ]

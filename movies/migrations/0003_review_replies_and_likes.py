from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ("movies", "0002_review_sticker_url"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterField(
            model_name="review", name="rating",
            field=models.PositiveSmallIntegerField(blank=True, null=True, validators=[MinValueValidator(1), MaxValueValidator(5)]),
        ),
        migrations.AddField(
            model_name="review", name="parent",
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name="replies", to="movies.review"),
        ),
        migrations.AddField(
            model_name="review", name="likes",
            field=models.ManyToManyField(blank=True, related_name="liked_reviews", to=settings.AUTH_USER_MODEL),
        ),
    ]

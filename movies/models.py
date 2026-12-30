from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=60, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=150)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name="movies")
    director = models.CharField(max_length=100)
    release_year = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1888), MaxValueValidator(2100)]
    )
    runtime = models.PositiveSmallIntegerField(
        help_text="Length in minutes",
        validators=[MinValueValidator(1), MaxValueValidator(600)],
    )
    description = models.TextField()
    cover = models.CharField(max_length=180, blank=True)
    featured = models.BooleanField(default=False)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="movies"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL, related_name="liked_movies", blank=True
    )

    class Meta:
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        return self.title

    def director_label(self):
        if self.title == "The Sopranos":
            return "Created by"
        return "Directed by"

    def average_rating(self):
        total = 0
        count = 0

        # Replies don't have a rating, so don't count them.
        for review in self.reviews.all():
            if review.rating is not None and review.parent_id is None:
                total += review.rating
                count += 1

        if count == 0:
            return None
        return round(total / count, 1)


class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="reviews")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviews"
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        null=True,
        blank=True,
    )
    text = models.TextField(max_length=1000)
    sticker = models.CharField(max_length=500, blank=True)
    parent = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.CASCADE, related_name="replies"
    )
    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL, blank=True, related_name="liked_reviews"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-pk"]

    def __str__(self):
        return f"{self.author} - {self.movie}"

    def sticker_is_image(self):
        return self.sticker.endswith((".gif", ".webp", ".png", ".jpg"))

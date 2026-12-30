import json
from pathlib import Path

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from movies.models import Genre, Movie, Review


class Command(BaseCommand):
    help = "Add movies, reviews and demo accounts"

    def handle(self, *args, **options):
        path = Path(__file__).resolve().parents[2] / "demo_data.json"
        with path.open(encoding="utf-8") as file:
            demo = json.load(file)

        User = get_user_model()
        users = {}

        for account in demo["accounts"]:
            user, created = User.objects.get_or_create(username=account["username"])
            if created:
                user.set_password(account["password"])
                user.is_staff = account["admin"]
                user.is_superuser = account["admin"]
                user.save()
            users[user.username] = user

        for item in demo["films"]:
            genre, _ = Genre.objects.get_or_create(name=item["genre"])
            movie, _ = Movie.objects.update_or_create(
                title=item["title"],
                defaults={
                    "genre": genre,
                    "director": item["director"],
                    "release_year": item["year"],
                    "runtime": item["runtime"],
                    "description": item["description"],
                    "author": users[item["author"]],
                    "cover": item["cover"],
                    "featured": item["featured"],
                },
            )

            for name in item["likes"]:
                movie.likes.add(users[name])

            # Create the reviews bottom to top so the first joke stays on top.
            for entry in reversed(item["reviews"]):
                review, _ = Review.objects.update_or_create(
                    movie=movie, author=users[entry["author"]], parent=None,
                    defaults={
                        "text": entry["text"],
                        "rating": entry["rating"],
                        "sticker": entry["sticker"],
                    },
                )

                for name in entry["likes"]:
                    review.likes.add(users[name])

                for reply in entry.get("replies", []):
                    Review.objects.update_or_create(
                        movie=movie, author=users[reply["author"]], parent=review,
                        defaults={"text": reply["text"]},
                    )

        self.stdout.write(self.style.SUCCESS("Demo data added."))

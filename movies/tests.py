from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Genre, Movie, Review


class MovieTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.owner = User.objects.create_user(username="owner", password="test-owner-123!")
        self.other = User.objects.create_user(username="other", password="test-other-123!")
        self.drama = Genre.objects.create(name="Drama")
        self.adventure = Genre.objects.create(name="Adventure")
        self.movie = Movie.objects.create(title="Blue Hour", genre=self.drama, director="Maya",
            release_year=2025, runtime=100, description="A sample movie.", author=self.owner)
        self.data = {"title": "New Movie", "genre": self.drama.pk, "director": "Maya",
            "release_year": 2026, "runtime": 110, "description": "A new movie."}

    def test_home_and_detail(self):
        self.assertContains(self.client.get(reverse("home")), self.movie.title)
        self.assertContains(self.client.get(reverse("movie_detail", args=[self.movie.pk])), "A sample movie.")

    def test_search(self):
        self.assertContains(self.client.get(reverse("home"), {"q": "blue"}), "Blue Hour")
        self.assertNotContains(self.client.get(reverse("home"), {"q": "zz"}), "Blue Hour")

    def test_genre_filter_and_missing_detail(self):
        self.assertContains(self.client.get(reverse("genre", args=[self.drama.pk])), "Blue Hour")
        self.assertNotContains(self.client.get(reverse("genre", args=[self.adventure.pk])), "Blue Hour")
        self.assertEqual(self.client.get(reverse("movie_detail", args=[9999])).status_code, 404)

    def test_visitor_cannot_create_or_review(self):
        self.assertEqual(self.client.get(reverse("movie_create")).status_code, 302)
        response = self.client.post(reverse("movie_detail", args=[self.movie.pk]), {"rating": 5, "text": "Great"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Review.objects.count(), 0)

    def test_create_sets_author(self):
        self.client.force_login(self.other)
        response = self.client.post(reverse("movie_create"), self.data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Movie.objects.get(title="New Movie").author, self.other)

    def test_only_owner_can_edit_or_delete(self):
        self.client.force_login(self.other)
        for name in ["movie_edit", "movie_delete"]:
            url = reverse(name, args=[self.movie.pk])
            self.assertEqual(self.client.get(url).status_code, 403)
            self.assertEqual(self.client.post(url, self.data).status_code, 403)
        self.assertTrue(Movie.objects.filter(pk=self.movie.pk).exists())

    def test_owner_can_edit_and_delete(self):
        self.client.force_login(self.owner)
        url = reverse("movie_edit", args=[self.movie.pk])
        self.assertContains(self.client.get(url), "Blue Hour")
        self.assertEqual(self.client.post(url, self.data).status_code, 302)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.title, "New Movie")
        delete_url = reverse("movie_delete", args=[self.movie.pk])
        self.assertEqual(self.client.get(delete_url).status_code, 200)
        self.assertTrue(Movie.objects.filter(pk=self.movie.pk).exists())
        self.assertRedirects(self.client.post(delete_url), reverse("home"))
        self.assertFalse(Movie.objects.filter(pk=self.movie.pk).exists())

    def test_invalid_form_and_review_rating(self):
        self.client.force_login(self.other)
        response = self.client.post(reverse("movie_create"), {**self.data, "runtime": 0})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Movie.objects.filter(title="New Movie").exists())
        detail = reverse("movie_detail", args=[self.movie.pk])
        self.assertEqual(self.client.post(detail, {"rating": 6, "text": "Invalid"}).status_code, 200)
        self.assertEqual(Review.objects.count(), 0)
        self.assertRedirects(self.client.post(detail, {"rating": 4, "text": "Good!"}), detail)
        self.assertEqual(self.movie.average_rating(), 4.0)
        self.assertEqual(self.movie.reviews.first().author, self.other)

    def test_like_toggle(self):
        self.client.force_login(self.other)
        url = reverse("toggle_like", args=[self.movie.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.assertEqual(self.movie.likes.count(), 1)
        self.client.post(url)
        self.assertEqual(self.movie.likes.count(), 0)

    def test_profile(self):
        self.assertContains(self.client.get(reverse("profile", args=["owner"])), "Blue Hour")

    def test_pagination(self):
        for number in range(12):
            Movie.objects.create(title=f"Extra {number}", genre=self.drama, director="Maya",
                release_year=2025, runtime=100, description="Sample", author=self.owner)
        first = self.client.get(reverse("home")).context["page"]
        second = self.client.get(reverse("home"), {"page": 2}).context["page"]
        self.assertEqual(len(first.object_list), 12)
        self.assertEqual(len(second.object_list), 1)
        self.assertFalse(set(first.object_list) & set(second.object_list))

    def test_featured_movie_is_still_searchable(self):
        self.movie.featured = True
        self.movie.save()
        response = self.client.get(reverse("home"))
        self.assertIn(self.movie, response.context["headlines"])
        self.assertNotIn(self.movie, response.context["page"].object_list)
        response = self.client.get(reverse("home"), {"q": "Blue Hour"})
        self.assertIn(self.movie, response.context["page"].object_list)

    def test_reply_and_review_like(self):
        review = Review.objects.create(
            movie=self.movie, author=self.owner, text="Great", rating=5
        )
        self.client.force_login(self.other)
        reply_url = reverse("review_reply", args=[review.pk])
        self.assertEqual(self.client.post(reply_url, {"text": "Agreed!"}).status_code, 302)
        self.assertEqual(review.replies.count(), 1)
        self.assertEqual(self.movie.average_rating(), 5.0)

        like_url = reverse("review_like", args=[review.pk])
        self.client.post(like_url)
        self.assertEqual(review.likes.count(), 1)
        self.client.post(like_url)
        self.assertEqual(review.likes.count(), 0)

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import MovieForm, ReplyForm, ReviewForm
from .models import Genre, Movie, Review


def home(request, genre_id=None):
    movies = Movie.objects.all()
    genre = None
    query = request.GET.get("q", "").strip()
    headlines = []

    if genre_id is not None:
        genre = get_object_or_404(Genre, pk=genre_id)
        movies = movies.filter(genre=genre)

    if query:
        movies = movies.filter(title__icontains=query)

    # Keep featured films on the first home page only.
    main_page = not query and genre is None
    if main_page:
        headlines = movies.filter(featured=True)
        movies = movies.filter(featured=False)

    paginator = Paginator(movies, 12)
    page = paginator.get_page(request.GET.get("page"))
    if page.number != 1:
        headlines = []

    first_films = page.object_list[:6]
    more_films = page.object_list[6:]

    context = {
        "genres": Genre.objects.all(),
        "active_genre": genre,
        "query": query,
        "page": page,
        "headlines": headlines,
        "first_films": first_films,
        "more_films": more_films,
    }
    return render(request, "movies/home.html", context)


def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.path)

        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.author = request.user
            review.save()
            return redirect("movie_detail", pk=pk)
    else:
        form = ReviewForm()

    reviews = movie.reviews.filter(parent=None)
    liked = False
    liked_review_ids = []

    if request.user.is_authenticated:
        liked = movie.likes.filter(pk=request.user.pk).exists()
        liked_review_ids = list(
            movie.reviews.filter(likes=request.user).values_list("pk", flat=True)
        )

    context = {
        "movie": movie,
        "reviews": reviews,
        "form": form,
        "liked": liked,
        "liked_review_ids": liked_review_ids,
    }
    return render(request, "movies/detail.html", context)


@login_required
def movie_create(request):
    if request.method == "POST":
        form = MovieForm(request.POST)
        if form.is_valid():
            movie = form.save(commit=False)
            movie.author = request.user
            movie.save()
            messages.success(request, "Film added.")
            return redirect("movie_detail", pk=movie.pk)
    else:
        form = MovieForm()

    return render(request, "movies/form.html", {
        "form": form,
        "heading": "Add a film",
    })


@login_required
def movie_edit(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if movie.author != request.user:
        raise PermissionDenied

    if request.method == "POST":
        form = MovieForm(request.POST, instance=movie)
        if form.is_valid():
            form.save()
            return redirect("movie_detail", pk=pk)
    else:
        form = MovieForm(instance=movie)

    return render(request, "movies/form.html", {
        "form": form,
        "heading": "Edit film",
        "movie": movie,
    })


@login_required
def movie_delete(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if movie.author != request.user:
        raise PermissionDenied

    if request.method == "POST":
        movie.delete()
        return redirect("home")

    return render(request, "movies/delete.html", {"movie": movie})


@login_required
@require_POST
def toggle_like(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    if movie.likes.filter(pk=request.user.pk).exists():
        movie.likes.remove(request.user)
    else:
        movie.likes.add(request.user)
    return redirect("movie_detail", pk=pk)


@login_required
@require_POST
def review_like(request, pk):
    review = get_object_or_404(Review, pk=pk)
    if review.likes.filter(pk=request.user.pk).exists():
        review.likes.remove(request.user)
    else:
        review.likes.add(request.user)

    url = reverse("movie_detail", args=[review.movie_id])
    return redirect(url + f"#review-{review.pk}")


@login_required
@require_POST
def review_reply(request, pk):
    review = get_object_or_404(Review, pk=pk, parent=None)
    form = ReplyForm(request.POST)

    if form.is_valid():
        Review.objects.create(
            movie=review.movie,
            author=request.user,
            parent=review,
            text=form.cleaned_data["text"],
        )
    else:
        messages.error(request, "Write a reply between 1 and 1000 characters.")

    url = reverse("movie_detail", args=[review.movie_id])
    return redirect(url + f"#review-{review.pk}")

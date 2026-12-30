from django.contrib.auth import get_user_model, login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render


def register(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "users/register.html", {"form": form})


def profile(request, username):
    User = get_user_model()
    member = get_object_or_404(User, username=username)

    context = {
        "profile_user": member,
        "movies": member.movies.all(),
        "reviews": member.reviews.all(),
    }
    return render(request, "users/profile.html", context)

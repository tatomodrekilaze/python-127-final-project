from django import forms

from .models import Movie, Review


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ["title", "genre", "director", "release_year", "runtime", "description"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }


class ReviewForm(forms.ModelForm):
    rating = forms.IntegerField(min_value=1, max_value=5, label="Rating (1 to 5)")

    class Meta:
        model = Review
        fields = ["rating", "text"]
        widgets = {
            "text": forms.Textarea(attrs={"rows": 3}),
        }
        labels = {"text": "Your review"}


class ReplyForm(forms.Form):
    text = forms.CharField(max_length=1000, strip=True)

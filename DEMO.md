# Demo notes

1. Open the home page. Show both featured films, genres, search and pagination.
2. Open a film. Show the review, rating, director, runtime and author.
3. Sign in as filmfan. Add a film, edit it and try entering an invalid runtime.
4. Write a review, reply to one, like and unlike a movie, then open a member profile.
5. Sign in as cinemabuff and try opening the edit URL for a film added by filmfan. It should be blocked.
6. Sign back in as filmfan and delete the test film using the confirmation form.
7. Register a new member and log out.
8. Show the admin page with demo_admin.
9. Run the tests and migration check.

## Code to understand

- movies/models.py: Genre, Movie and Review. ForeignKey connects records. A ManyToManyField keeps likes. average_rating adds the review ratings and divides by their count.
- movies/views.py: regular functions that receive a request, get data with the ORM, and render or redirect. Edit/delete check the author. The Paginator splits the results into pages.
- movies/forms.py: ModelForm uses the fields on Movie and Review and validates the input.
- users/views.py: Django's UserCreationForm registers a user; Django's login and logout views handle sessions.
- templates/base.html: the shared page and menu. POST forms have csrf_token.
- movies/demo_data.json: the fictional users, movies and reviews used by the seed command.

## Small live change

Change the Paginator size in movies/views.py from 12 to 8 and reload the film list. Restore 12 when finished.

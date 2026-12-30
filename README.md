# After Credits

A small Django movie catalog. Browse films by genre, review them and see what other members have added. The two featured horror films are jokes about the Python course.

![Homepage](screenshot.jpg)

## Run locally

You need Python 3.12 or newer and uv. In the project directory:

```bash
uv sync
uv run python manage.py runserver
```

Open http://127.0.0.1:8000. The included SQLite database already has sample films and accounts.

If you want to start with a new database:

```bash
uv run python manage.py migrate
uv run python manage.py seed_demo
```

## Demo logins

These passwords are only for the local example data. They are not real account passwords.

| Account | Username | Password |
| --- | --- | --- |
| Admin | demo_admin | MovieDemoAdmin!26 |
| Member | filmfan | MovieDemoFan!26 |
| Member | cinemabuff | MovieDemoBuff!26 |

Admin page: http://127.0.0.1:8000/admin/

## Features

- Film list, genre filtering, title search and pagination
- Film details and reviews
- Register, login and logout
- Create, edit and delete films (only the person who added a film can edit or delete it)
- Member profiles, film likes, review likes and replies
- Admin page and sample movies

## Tests

```bash
uv run python manage.py test
uv run python manage.py makemigrations --check
```

The project has two apps: `movies` and `users`. Django templates are in `templates/` and CSS and JS files are in `static/`. The example data is in `movies/demo_data.json`. See ARTWORK.md for sources of the images and reactions.

## Credits and references

- [Python 127 course repository](https://github.com/PythonADI/python-127) — project brief, requirements and course material.
- [Flixly](https://github.com/bhavya21A/flixly) — reference for movie browsing and navigation patterns. The After Credits implementation is separate.
- [Django documentation](https://docs.djangoproject.com/en/5.2/) — examples and APIs for models, views, forms, authentication and pagination.
- ChatGPT — AI assistance with implementation, English and Georgian wording, debugging and test preparation.
- Film images and reaction media are credited in [ARTWORK.md](ARTWORK.md). The demo members, comments and account credentials are fictional.

### Django docs for reviewing the code

- [Django tutorial](https://docs.djangoproject.com/en/5.2/intro/tutorial01/)
- [Models](https://docs.djangoproject.com/en/5.2/topics/db/models/)
- [ModelForms](https://docs.djangoproject.com/en/5.2/topics/forms/modelforms/)
- [Authentication](https://docs.djangoproject.com/en/5.2/topics/auth/default/)
- [Pagination](https://docs.djangoproject.com/en/5.2/topics/pagination/)

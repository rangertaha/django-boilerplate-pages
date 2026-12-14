# django-boilerplate-pages

[![CI](https://github.com/rangertaha/django-boilerplate-pages/actions/workflows/ci.yml/badge.svg)](https://github.com/rangertaha/django-boilerplate-pages/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https://rangertaha.github.io/django-boilerplate-pages/badges/coverage.json)](https://rangertaha.github.io/django-boilerplate-pages/)
[![PyPI](https://img.shields.io/pypi/v/django-boilerplate-pages)](https://pypi.org/project/django-boilerplate-pages/)
[![Python](https://img.shields.io/pypi/pyversions/django-boilerplate-pages)](https://pypi.org/project/django-boilerplate-pages/)
[![Docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://rangertaha.github.io/django-boilerplate-pages/)
[![License](https://img.shields.io/github/license/rangertaha/django-boilerplate-pages)](LICENSE)

A reusable Django app for hierarchical pages and sections, built on
[django-mptt](https://github.com/django-mptt/django-mptt).

Sections group pages into a site navigation tree. Pages can be nested,
ordered, and kept as drafts until they're published. Both are managed in the
Django admin.

* Section and page trees with ordering
* Slugs generated from the name or title when left blank
* Draft, Published and Hidden page status
* Class-based views and URLs for sections and nested pages

## Requirements

* Python 3.12+
* [Django](https://www.djangoproject.com/) 5.2 LTS
* [django-mptt](https://github.com/django-mptt/django-mptt)

## Installation

```bash
pip install django-boilerplate-pages
```

## Configuration

Add `mptt` and `pages` to your `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "mptt",
    "pages",
]
```

Include the app's URLs in your project's `urls.py`:

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("pages.urls")),
]
```

Then create the tables:

```bash
python manage.py migrate
```

## Usage

Add sections and pages in the Django admin. Sections are served at
`/<section>`, top-level pages at `/<section>/<page>` and nested pages at
`/<section>/<parents>/<page>`. Draft pages return 404 until they're set to
Published or Hidden.

There's a demo project in `example/`:

```bash
cd example
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Docs: https://rangertaha.github.io/django-boilerplate-pages/

## Development

```bash
uv sync --all-extras
uv run pytest
uv run ruff check .
uv run mypy
```

## TODO

* Move the bundled SmartAdmin theme (about 24 MB in `pages/static`) out of the app
* Stop rebuilding the whole page tree on every `Page.save()`

# Usage

## Settings

Add `mptt` and `pages` to `INSTALLED_APPS`:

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

## URLs

| URL | Name | View |
|---|---|---|
| `/` | `index` | `IndexView` |
| `/<section>` | `section` | `SectionView` |
| `/<section>/<page>` | `top-page` | `PageView` |
| `/<section>/<parents>/<page>` | `child-page` | `PageView` |

`SectionView` serves active top-level sections. `PageView` serves active
pages with the Published or Hidden status. Draft pages return 404, and so
does a page URL whose section slug is unknown or inactive.

## Slugs

A blank slug is filled from the section name or page title when the record
is saved. If another record already has that slug, a `-2`, `-3`... suffix is
added, so two pages titled "Intro" get `intro` and `intro-2`.

## Templates

All views render `pages/index.html`, which uses the bundled SmartAdmin
theme from `pages/static`. Override `pages/index.html` in your project's
template directory to use your own layout. The views add these to the
context:

- `section`: the current `Section` (section and page views)
- `page`: the current `Page` (page views)
- `sections`: active top-level sections, for navigation

## Example project

The repository has a demo project in `example/`:

```bash
cd example
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-13

First release on PyPI.

### Changed

- Draft pages are no longer served; `PageView` returns 404 for them.
  Published and Hidden pages are served as before. `Page.status` defaults
  to Draft, so set existing pages to Published when upgrading.
- Requires Python 3.12+ and Django 5.2 LTS (was Python 2 and Django 1.9).
  django-mptt 0.22 or later.
- Packaging moved from `setup.py` to `pyproject.toml` (hatchling), with a
  committed `uv.lock`.
- Regenerated the initial migration for Django 5.2 (`BigAutoField` keys).
- Modernized the example project (`MIDDLEWARE`, `path()` URLconf).
- README moved to Markdown.

### Added

- Test suite (pytest-django) with a coverage gate of 80%.
- CI on Python 3.12, 3.13 and 3.14 with Ruff, mypy, a missing-migrations
  check, pip-audit and a docs build.
- Sphinx docs on GitHub Pages and a Read the Docs config.
- PyPI publishing on version tags with trusted publishing, and a GitHub
  release with checksums.
- Dependabot, CodeQL, security policy and contributing guide.

### Fixed

- Blank slugs that matched an existing record raised `IntegrityError`.
  Generated slugs now get a `-2`, `-3` suffix.
- A page URL with an unknown or inactive section returned a 500 instead of
  a 404.
- The `sections` navigation context included inactive and child sections.
- Breadcrumb links for nested pages all used the top-page URL.
- A stray `{` was printed before the main panel, and CDN assets were loaded
  over http.
- Swapped `created`/`updated` timestamp options on `Page` and `Section`
  (migration `0002`).
- Admin search fields included non-text fields.
- Templates used `{% load staticfiles %}` and the `length_is` filter, both
  removed from Django, and the `menu` tag library had no `register`.
- Python 2 code: implicit relative imports, `__unicode__`, `ugettext_lazy`,
  `django.core.urlresolvers` and missing `on_delete` on the tree relations.

### Removed

- Unused dependencies (django-suit, django-admin-tools, reportlab, Pillow and
  others), the Travis config, PHP demo scripts under `pages/static`, and the
  dead `choices`, `serializers`, `forms` and `signals` modules.

## [0.1.2] - 2016-05-04

Initial development version (never tagged or published to PyPI; the version
number comes from the original `pages/__init__.py` / `setup.py` metadata).

### Added

- `pages` reusable Django app with MPTT-backed `Page` and `Section` tree
  models, automatic slug generation via `pre_save` signals, Draft/Published/
  Hidden page statuses and active/public flags.
- Django admin integration for both models.
- Class-based views (`IndexView`, `SectionView`, `PageView`) with navigation
  mixins, URL patterns and SmartAdmin/Bootstrap-based templates and static
  assets.
- `example/` demo project (originally Django 1.9 / Python 2).
- MIT license.

[Unreleased]: https://github.com/rangertaha/django-boilerplate-pages/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/rangertaha/django-boilerplate-pages/releases/tag/v0.2.0

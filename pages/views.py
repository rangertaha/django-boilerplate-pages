from django.views.generic.base import TemplateView
from django.views.generic.detail import DetailView

from .mixins import NavBarMixin, PageMixin
from .models import DRAFT, Page, Section


class IndexView(TemplateView):
    template_name = "pages/index.html"


class SectionView(DetailView, NavBarMixin):
    model = Section
    template_name = "pages/index.html"

    def get_queryset(self):
        return self.model.objects.filter(active=True, parent__isnull=True)


class PageView(DetailView, PageMixin):
    model = Page
    template_name = "pages/index.html"

    def get_queryset(self):
        return self.model.objects.filter(
            active=True, slug=self.kwargs.get("slug", None)
        ).exclude(status=DRAFT)

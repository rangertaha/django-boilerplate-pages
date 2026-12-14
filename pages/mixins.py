from django.shortcuts import get_object_or_404
from django.views.generic.base import ContextMixin

from .models import Section


class NavBarMixin(ContextMixin):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["sections"] = Section.objects.filter(active=True, parent__isnull=True)
        return context


class MenuMixin(ContextMixin):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section = self.kwargs.get("section", None)
        context["section"] = get_object_or_404(Section, slug=section, active=True)
        return context


class PageMixin(NavBarMixin, MenuMixin):
    pass

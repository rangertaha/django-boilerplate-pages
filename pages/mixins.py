from django.views.generic.base import ContextMixin

from .models import Section


class NavBarMixin(ContextMixin):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["sections"] = Section.objects.filter().distinct()
        return context


class MenuMixin(ContextMixin):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section = self.kwargs.get("section", None)
        context["section"] = Section.objects.get(slug=section)
        return context


class PageMixin(NavBarMixin, MenuMixin):
    pass

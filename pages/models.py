from django.db import models
from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.template.defaultfilters import slugify
from django.utils.translation import gettext_lazy as _
from mptt.models import MPTTModel, TreeForeignKey

DRAFT, PUBLISHED, HIDDEN = 0, 1, 2

STATUSES = (
    (DRAFT, _("Draft")),
    (PUBLISHED, _("Published")),
    (HIDDEN, _("Hidden")),
)


class Page(MPTTModel):
    """A content page. Pages form a tree through ``parent``."""

    order = models.IntegerField(blank=True, null=True)
    title = models.CharField(max_length=512, blank=True, null=True)
    slug = models.SlugField(max_length=512, blank=True, null=True, unique=True)
    subtitle = models.CharField(max_length=512, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    body = models.TextField(blank=True, null=True)

    # Related
    parent = TreeForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="children",
        db_index=True,
    )

    # Metadata
    created = models.DateTimeField(_("Created"), auto_now_add=True)
    updated = models.DateTimeField(_("Updated"), auto_now=True)
    active = models.BooleanField(_("Active"), default=True)
    status = models.IntegerField(_("Status"), choices=STATUSES, default=DRAFT)

    class MPTTMeta:
        order_insertion_by = ("order",)

    class Meta:
        ordering = ("order",)
        verbose_name_plural = "Pages"

    # It is required to rebuild tree after save, when using order for mptt-tree
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        Page.objects.rebuild()

    def __str__(self):
        return self.slug


class Section(MPTTModel):
    """A navigation section holding pages. Sections form a tree too."""

    order = models.IntegerField(blank=True, null=True)
    name = models.CharField(max_length=32)
    slug = models.SlugField(max_length=64, blank=True, unique=True, db_index=True)
    description = models.TextField(blank=True, null=True)
    text = models.TextField(blank=True, null=True)

    # Related
    parent = TreeForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="children",
        db_index=True,
    )
    pages = models.ManyToManyField(Page, blank=True, limit_choices_to={"active": True})

    # Metadata
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    public = models.BooleanField(default=True)
    active = models.BooleanField(default=True)

    class MPTTMeta:
        order_insertion_by = ("order",)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return self.slug


def unique_slug(instance, value):
    """Slugify ``value``, adding ``-2``, ``-3``... if another row has it."""
    model = type(instance)
    max_length = model._meta.get_field("slug").max_length
    base = slugify(value or "")[:max_length] or model._meta.model_name
    others = model._default_manager.exclude(pk=instance.pk)
    slug, n = base, 2
    while others.filter(slug=slug).exists():
        suffix = f"-{n}"
        slug = base[: max_length - len(suffix)] + suffix
        n += 1
    return slug


@receiver(pre_save, sender=Section)
def slugify_section_name(sender, **kwargs):
    section = kwargs["instance"]
    if not section.slug:
        section.slug = unique_slug(section, section.name)


@receiver(pre_save, sender=Page)
def slugify_page_title(sender, **kwargs):
    page = kwargs["instance"]
    if not page.slug:
        page.slug = unique_slug(page, page.title)

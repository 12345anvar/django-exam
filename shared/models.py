from django.db import models


class ManagedPage(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    title = models.CharField(max_length=200, blank=True)
    subtitle = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True)
    meta_title = models.CharField(max_length=200, blank=True)
    meta_keywords = models.CharField(max_length=255, blank=True)
    meta_description = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to='pages/heroes/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ('name',)
        verbose_name = 'Managed Page'
        verbose_name_plural = 'Managed Pages'

    def __str__(self):
        return self.name


class PageSection(models.Model):
    page = models.ForeignKey(
        ManagedPage,
        on_delete=models.CASCADE,
        related_name='sections',
    )
    name = models.CharField(max_length=120)
    heading = models.CharField(max_length=200, blank=True)
    subheading = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True)
    image = models.ImageField(upload_to='pages/sections/', blank=True, null=True)
    link_text = models.CharField(max_length=80, blank=True)
    link_url = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order', 'id')
        verbose_name = 'Page Section'
        verbose_name_plural = 'Page Sections'

    def __str__(self):
        return f'{self.page.name} - {self.name}'

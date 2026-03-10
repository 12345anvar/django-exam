from django.contrib import admin

from .models import ManagedPage, PageSection


class PageSectionInline(admin.TabularInline):
    model = PageSection
    extra = 1
    fields = ('name', 'heading', 'order', 'is_active')
    ordering = ('order', 'id')


@admin.register(ManagedPage)
class ManagedPageAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'slug', 'title', 'subtitle')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [PageSectionInline]


@admin.register(PageSection)
class PageSectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'page', 'order', 'is_active')
    list_filter = ('page', 'is_active')
    search_fields = ('name', 'heading', 'subheading')
    ordering = ('page', 'order', 'id')

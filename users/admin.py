from django.contrib import admin

from .models import ContactDetail, FAQItem


@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')
    ordering = ('order', 'id')


@admin.register(ContactDetail)
class ContactDetailAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('label', 'value')
    ordering = ('order', 'id')

from django.db import models


class FAQItem(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order', 'id')
        verbose_name = 'FAQ Item'
        verbose_name_plural = 'FAQ Items'

    def __str__(self):
        return self.question


class ContactDetail(models.Model):
    label = models.CharField(max_length=120)
    value = models.CharField(max_length=255)
    icon_class = models.CharField(max_length=80, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('order', 'id')
        verbose_name = 'Contact Detail'
        verbose_name_plural = 'Contact Details'

    def __str__(self):
        return f'{self.label}: {self.value}'

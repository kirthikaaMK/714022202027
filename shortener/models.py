from django.db import models
from django.utils import timezone

class ShortURL(models.Model):
    original_url = models.URLField()
    shortcode = models.CharField(max_length=10, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expiry = models.DateTimeField()

    def is_valid(self):
        return timezone.now() < self.expiry

    def __str__(self):
        return f"{self.shortcode} -> {self.original_url}"

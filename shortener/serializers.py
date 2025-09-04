from rest_framework import serializers
from .models import ShortURL
from django.utils import timezone
from datetime import timedelta

class ShortURLSerializer(serializers.ModelSerializer):
    validity = serializers.IntegerField(required=False, default=30)

    class Meta:
        model = ShortURL
        fields = ["original_url", "shortcode", "validity"]

    def create(self, validated_data):
        validity = validated_data.pop("validity", 30)
        expiry_time = timezone.now() + timedelta(minutes=validity)
        short_url = ShortURL.objects.create(expiry=expiry_time, **validated_data)
        return short_url

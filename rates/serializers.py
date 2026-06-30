from rest_framework import serializers
from .models import Rate, Provider


class ProviderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Provider
        fields = "__all__"


class RateSerializer(serializers.ModelSerializer):
    provider = ProviderSerializer()

    class Meta:
        model = Rate
        fields = "__all__"
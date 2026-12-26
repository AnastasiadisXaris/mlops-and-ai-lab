from rest_framework import serializers

from .models import PredictionRequest


class PredictionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = PredictionRequest
        fields = ["id", "features", "prediction", "status", "created_at", "updated_at"]
        read_only_fields = ["id", "prediction", "status", "created_at", "updated_at"]

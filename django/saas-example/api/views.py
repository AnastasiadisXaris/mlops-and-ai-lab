from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import PredictionRequest
from .serializers import PredictionRequestSerializer
from .tasks import run_prediction


@api_view(["GET"])
def health(request):
    return Response({"status": "ok"})


class PredictionRequestViewSet(ModelViewSet):
    queryset = PredictionRequest.objects.all().order_by("-created_at")
    serializer_class = PredictionRequestSerializer

    def perform_create(self, serializer):
        instance = serializer.save()
        run_prediction.delay(instance.pk)

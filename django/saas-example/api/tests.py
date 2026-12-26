from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from .models import PredictionRequest


@override_settings(CELERY_TASK_ALWAYS_EAGER=True)
class PredictionRequestApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_health(self):
        response = self.client.get("/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_create_prediction_request(self):
        response = self.client.post("/api/prediction-requests/", {"features": {"a": 2.0, "b": 4.0}}, format="json")
        self.assertEqual(response.status_code, 201)
        req = PredictionRequest.objects.get(pk=response.json()["id"])
        self.assertEqual(req.status, PredictionRequest.Status.DONE)
        self.assertEqual(req.prediction, 3.0)

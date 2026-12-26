from celery import shared_task

from .models import PredictionRequest


@shared_task
def run_prediction(request_id):
    req = PredictionRequest.objects.get(pk=request_id)
    try:
        values = [float(v) for v in req.features.values()]
        req.prediction = sum(values) / len(values) if values else 0.0
        req.status = PredictionRequest.Status.DONE
    except Exception:
        req.status = PredictionRequest.Status.FAILED
        req.save(update_fields=["status", "updated_at"])
        raise
    req.save(update_fields=["prediction", "status", "updated_at"])
    return req.prediction

from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.views import PredictionRequestViewSet, health

router = DefaultRouter()
router.register("prediction-requests", PredictionRequestViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", health),
    path("api/", include(router.urls)),
]

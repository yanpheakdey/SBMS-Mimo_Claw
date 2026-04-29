from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet, InteractionViewSet

router = DefaultRouter()
router.register("customers", CustomerViewSet, basename="customers")
router.register("interactions", InteractionViewSet, basename="interactions")

urlpatterns = [
    path("", include(router.urls)),
]

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrderViewSet, InvoiceViewSet, PaymentViewSet

router = DefaultRouter()
router.register("orders", OrderViewSet, basename="orders")
router.register("invoices", InvoiceViewSet, basename="invoices")
router.register("payments", PaymentViewSet, basename="payments")

urlpatterns = [
    path("", include(router.urls)),
]

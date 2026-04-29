from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, Q
from django.utils import timezone
from .models import Order, OrderItem, Invoice, Payment
from .serializers import OrderSerializer, InvoiceSerializer, PaymentSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.select_related("customer", "created_by").prefetch_related("items__product").all()
    serializer_class = OrderSerializer
    filterset_fields = ["status", "customer"]
    search_fields = ["order_number", "customer__contact_name"]
    ordering_fields = ["created_at", "total", "order_date"]

    def perform_create(self, serializer):
        order = serializer.save(created_by=self.request.user)
        # Auto-generate order number
        order.order_number = f"ORD-{order.id.hex[:8].upper()}"
        order.save(update_fields=["order_number"])

    @action(detail=True, methods=["post"])
    def confirm(self, request, pk=None):
        order = self.get_object()
        order.status = Order.Status.CONFIRMED
        order.save(update_fields=["status"])
        # Deduct stock
        for item in order.items.select_related("product"):
            item.product.stock_quantity -= item.quantity
            item.product.save(update_fields=["stock_quantity"])
        return Response(OrderSerializer(order).data)


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("customer", "order").all()
    serializer_class = InvoiceSerializer
    filterset_fields = ["status", "customer"]
    search_fields = ["invoice_number"]

    def perform_create(self, serializer):
        invoice = serializer.save(issued_by=self.request.user)
        invoice.invoice_number = f"INV-{invoice.id.hex[:8].upper()}"
        invoice.save(update_fields=["invoice_number"])

    @action(detail=True, methods=["post"])
    def mark_paid(self, request, pk=None):
        invoice = self.get_object()
        invoice.status = Invoice.Status.PAID
        invoice.paid_date = timezone.now().date()
        invoice.save(update_fields=["status", "paid_date"])
        return Response(InvoiceSerializer(invoice).data)


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related("invoice").all()
    serializer_class = PaymentSerializer
    filterset_fields = ["invoice", "method"]

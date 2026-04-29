from rest_framework import serializers
from .models import Order, OrderItem, Invoice, Payment


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = OrderItem
        fields = [
            "id", "product", "product_name", "quantity",
            "unit_price", "tax_rate", "line_total",
        ]
        read_only_fields = ["id", "line_total"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    customer_name = serializers.CharField(source="customer.contact_name", read_only=True)
    created_by_name = serializers.CharField(source="created_by.get_full_name", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id", "order_number", "customer", "customer_name",
            "created_by", "created_by_name", "status",
            "subtotal", "tax_amount", "total", "notes",
            "order_date", "due_date", "items", "created_at",
        ]
        read_only_fields = ["id", "order_number", "subtotal", "tax_amount", "total", "created_by", "created_at"]


class InvoiceSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source="customer.contact_name", read_only=True)

    class Meta:
        model = Invoice
        fields = [
            "id", "invoice_number", "order", "customer", "customer_name",
            "issued_by", "status", "subtotal", "tax_amount", "total",
            "issued_date", "due_date", "paid_date", "pdf_path", "created_at",
        ]
        read_only_fields = ["id", "invoice_number", "issued_by", "issued_date", "created_at"]


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ["id", "invoice", "amount", "method", "reference", "paid_at"]
        read_only_fields = ["id", "paid_at"]

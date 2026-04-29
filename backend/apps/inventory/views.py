from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum, F
from .models import Category, Product
from .serializers import CategorySerializer, ProductListSerializer, ProductDetailSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.prefetch_related("products").all()
    serializer_class = CategorySerializer
    filterset_fields = ["parent"]
    search_fields = ["name"]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category").all()
    filterset_fields = ["category", "is_active", "is_active"]
    search_fields = ["sku", "name", "description"]
    ordering_fields = ["name", "unit_price", "stock_quantity", "created_at"]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ProductDetailSerializer
        return ProductListSerializer

    @action(detail=False, methods=["get"])
    def low_stock(self, request):
        """Products at or below their low-stock threshold."""
        qs = self.get_queryset().filter(stock_quantity__lte=F("low_stock_threshold"))
        serializer = ProductListSerializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"])
    def summary(self, request):
        """Inventory value summary."""
        total_products = Product.objects.filter(is_active=True).count()
        total_value = Product.objects.filter(is_active=True).aggregate(
            value=Sum(F("stock_quantity") * F("cost_price"))
        )["value"] or 0
        low_stock_count = Product.objects.filter(
            is_active=True, stock_quantity__lte=F("low_stock_threshold")
        ).count()
        return Response({
            "total_products": total_products,
            "total_inventory_value": float(total_value),
            "low_stock_count": low_stock_count,
        })

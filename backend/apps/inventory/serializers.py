from rest_framework import serializers
from .models import Category, Product


class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.IntegerField(source="products.count", read_only=True)

    class Meta:
        model = Category
        fields = ["id", "name", "description", "parent", "product_count", "created_at"]
        read_only_fields = ["id", "created_at"]


class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True, default="")
    is_low_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "sku", "name", "category", "category_name",
            "unit_price", "cost_price", "stock_quantity",
            "low_stock_threshold", "is_low_stock", "is_active", "tax_rate",
        ]


class ProductDetailSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True, default="")
    is_low_stock = serializers.BooleanField(read_only=True)
    margin = serializers.FloatField(read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "sku", "name", "description", "category", "category_name",
            "unit_price", "cost_price", "stock_quantity", "low_stock_threshold",
            "is_low_stock", "is_active", "tax_rate", "margin",
            "created_at", "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

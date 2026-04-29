from rest_framework import serializers
from .models import Expense


class ExpenseSerializer(serializers.ModelSerializer):
    submitted_by_name = serializers.CharField(
        source="submitted_by.get_full_name", read_only=True
    )
    approved_by_name = serializers.CharField(
        source="approved_by.get_full_name", read_only=True, default=""
    )

    class Meta:
        model = Expense
        fields = [
            "id", "category", "description", "amount", "expense_date",
            "receipt_path", "submitted_by", "submitted_by_name",
            "approved_by", "approved_by_name", "status", "notes",
            "created_at", "updated_at",
        ]
        read_only_fields = ["id", "submitted_by", "approved_by", "created_at", "updated_at"]

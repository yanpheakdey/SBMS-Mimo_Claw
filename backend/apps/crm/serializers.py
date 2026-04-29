from rest_framework import serializers
from .models import Customer, Interaction


class InteractionSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.get_full_name", read_only=True)

    class Meta:
        model = Interaction
        fields = [
            "id", "customer", "user", "user_name", "type",
            "subject", "description", "interaction_at",
        ]
        read_only_fields = ["id", "user", "interaction_at"]


class CustomerListSerializer(serializers.ModelSerializer):
    assigned_to_name = serializers.CharField(
        source="assigned_to.get_full_name", read_only=True, default=""
    )
    interaction_count = serializers.IntegerField(source="interactions.count", read_only=True)

    class Meta:
        model = Customer
        fields = [
            "id", "company_name", "contact_name", "email", "phone",
            "lead_status", "lead_source", "assigned_to", "assigned_to_name",
            "interaction_count", "created_at",
        ]


class CustomerDetailSerializer(serializers.ModelSerializer):
    interactions = InteractionSerializer(many=True, read_only=True)
    assigned_to_name = serializers.CharField(
        source="assigned_to.get_full_name", read_only=True, default=""
    )

    class Meta:
        model = Customer
        fields = [
            "id", "company_name", "contact_name", "email", "phone",
            "address", "lead_status", "lead_source", "notes",
            "assigned_to", "assigned_to_name", "interactions",
            "created_at", "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

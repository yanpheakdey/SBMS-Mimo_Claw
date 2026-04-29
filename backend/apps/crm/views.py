from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Q
from .models import Customer, Interaction
from .serializers import (
    CustomerListSerializer, CustomerDetailSerializer, InteractionSerializer,
)
from apps.users.permissions import IsAdminOrManager


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.select_related("assigned_to").all()
    filterset_fields = ["lead_status", "assigned_to", "lead_source"]
    search_fields = ["contact_name", "company_name", "email"]
    ordering_fields = ["created_at", "contact_name", "lead_status"]

    def get_serializer_class(self):
        if self.action == "retrieve":
            return CustomerDetailSerializer
        return CustomerListSerializer

    def perform_create(self, serializer):
        serializer.save()

    @action(detail=False, methods=["get"])
    def pipeline(self, request):
        """Lead pipeline summary grouped by status."""
        data = (
            Customer.objects.values("lead_status")
            .annotate(count=Count("id"))
            .order_by("lead_status")
        )
        return Response(data)


class InteractionViewSet(viewsets.ModelViewSet):
    serializer_class = InteractionSerializer
    filterset_fields = ["customer", "type", "user"]
    search_fields = ["subject", "description"]

    def get_queryset(self):
        return Interaction.objects.select_related("user", "customer").all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

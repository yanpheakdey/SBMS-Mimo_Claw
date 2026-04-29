from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from .models import Expense
from .serializers import ExpenseSerializer
from apps.users.permissions import IsAdminOrManager


class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.select_related("submitted_by", "approved_by").all()
    serializer_class = ExpenseSerializer
    filterset_fields = ["status", "category", "submitted_by"]
    search_fields = ["description", "category"]
    ordering_fields = ["expense_date", "amount"]

    def perform_create(self, serializer):
        serializer.save(submitted_by=self.request.user)

    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrManager])
    def approve(self, request, pk=None):
        expense = self.get_object()
        expense.status = Expense.Status.APPROVED
        expense.approved_by = request.user
        expense.save(update_fields=["status", "approved_by"])
        return Response(ExpenseSerializer(expense).data)

    @action(detail=True, methods=["post"], permission_classes=[IsAdminOrManager])
    def reject(self, request, pk=None):
        expense = self.get_object()
        expense.status = Expense.Status.REJECTED
        expense.approved_by = request.user
        expense.save(update_fields=["status", "approved_by"])
        return Response(ExpenseSerializer(expense).data)

    @action(detail=False, methods=["get"])
    def summary(self, request):
        """Monthly expense summary by category."""
        now = timezone.now()
        start = now.replace(day=1)
        qs = Expense.objects.filter(
            status=Expense.Status.APPROVED,
            expense_date__gte=start.date(),
        )
        by_category = qs.values("category").annotate(total=Sum("amount")).order_by("-total")
        grand_total = qs.aggregate(total=Sum("amount"))["total"] or 0
        return Response({
            "month": start.strftime("%Y-%m"),
            "by_category": list(by_category),
            "grand_total": float(grand_total),
        })

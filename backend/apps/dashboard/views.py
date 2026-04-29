from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta
from apps.sales.models import Order, Invoice
from apps.crm.models import Customer
from apps.inventory.models import Product
from apps.expenses.models import Expense


class DashboardView(APIView):
    """Aggregated KPI data for the main dashboard."""

    def get(self, request):
        now = timezone.now()
        month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        thirty_days_ago = now - timedelta(days=30)

        # --- Sales ---
        monthly_sales = Order.objects.filter(
            status__in=[Order.Status.CONFIRMED, Order.Status.COMPLETED],
            created_at__gte=month_start,
        ).aggregate(total=Sum("total"), count=Count("id"))

        # --- Revenue (paid invoices) ---
        monthly_revenue = Invoice.objects.filter(
            status=Invoice.Status.PAID,
            paid_date__gte=month_start.date(),
        ).aggregate(total=Sum("total"))

        # --- Pending Orders ---
        pending_orders = Order.objects.filter(
            status__in=[Order.Status.DRAFT, Order.Status.CONFIRMED, Order.Status.SHIPPED],
        ).aggregate(count=Count("id"), total=Sum("total"))

        # --- Expenses ---
        monthly_expenses = Expense.objects.filter(
            status=Expense.Status.APPROVED,
            expense_date__gte=month_start.date(),
        ).aggregate(total=Sum("amount"))

        # --- Customers ---
        total_customers = Customer.objects.count()
        new_customers = Customer.objects.filter(created_at__gte=month_start).count()

        # --- Inventory ---
        total_products = Product.objects.filter(is_active=True).count()
        low_stock = Product.objects.filter(
            is_active=True, stock_quantity__lte=10
        ).count()

        # --- Sales Trend (last 6 months) ---
        sales_trend = []
        for i in range(5, -1, -1):
            m = (now.month - i - 1) % 12 + 1
            y = now.year - ((now.month - i - 1) // 12)
            from datetime import date
            start = date(y, m, 1)
            if m == 12:
                end = date(y + 1, 1, 1)
            else:
                end = date(y, m + 1, 1)
            total = Invoice.objects.filter(
                status=Invoice.Status.PAID,
                paid_date__gte=start,
                paid_date__lt=end,
            ).aggregate(total=Sum("total"))["total"] or 0
            sales_trend.append({
                "month": start.strftime("%Y-%m"),
                "total": float(total),
            })

        return Response({
            "monthly_sales": {
                "total": float(monthly_sales["total"] or 0),
                "count": monthly_sales["count"],
            },
            "monthly_revenue": float(monthly_revenue["total"] or 0),
            "pending_orders": {
                "count": pending_orders["count"],
                "total": float(pending_orders["total"] or 0),
            },
            "monthly_expenses": float(monthly_expenses["total"] or 0),
            "customers": {
                "total": total_customers,
                "new_this_month": new_customers,
            },
            "inventory": {
                "total_products": total_products,
                "low_stock_count": low_stock,
            },
            "sales_trend": sales_trend,
        })

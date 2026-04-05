from django.db.models import Sum, DecimalField
from django.db.models.functions import Coalesce, TruncMonth
from .models import FinancialRecord, TransactionType

class FinanceService:
    @staticmethod
    def get_dashboard_summary():
        records = FinancialRecord.objects.filter(is_deleted=False)
        income = records.filter(type=TransactionType.INCOME).aggregate(
            total=Coalesce(Sum('amount'), 0, output_field=DecimalField())
        )['total']
        expense = records.filter(type=TransactionType.EXPENSE).aggregate(
            total=Coalesce(Sum('amount'), 0, output_field=DecimalField())
        )['total']
        
        return {
            'total_income': income,
            'total_expense': expense,
            'net_balance': income - expense
        }

    @staticmethod
    def get_category_wise_expenses():
        records = FinancialRecord.objects.filter(is_deleted=False, type=TransactionType.EXPENSE)
        res = records.values('category').annotate(
            total_amount=Coalesce(Sum('amount'), 0, output_field=DecimalField())
        ).order_by('-total_amount')
        return {item['category']: item['total_amount'] for item in res}

    @staticmethod
    def get_trends():
        records = FinancialRecord.objects.filter(is_deleted=False)
        trends = records.annotate(month=TruncMonth('date')).values('month', 'type').annotate(
            total=Coalesce(Sum('amount'), 0, output_field=DecimalField())
        ).order_by('month')
        
        data = {}
        for row in trends:
            month_str = row['month'].strftime('%Y-%m')
            t_type = row['type']
            if month_str not in data:
                data[month_str] = {'Income': 0, 'Expense': 0}
            data[month_str][t_type] = row['total']
            
        return data

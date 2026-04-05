from rest_framework import serializers
from .models import FinancialRecord, TransactionType

class FinancialRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinancialRecord
        fields = ['id', 'amount', 'type', 'category', 'date', 'description', 'created_by', 'created_at', 'is_deleted']
        read_only_fields = ['id', 'created_by', 'created_at', 'is_deleted']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value

    def validate_type(self, value):
        if value not in TransactionType.values:
            raise serializers.ValidationError(f"Type must be either {TransactionType.INCOME} or {TransactionType.EXPENSE}.")
        return value

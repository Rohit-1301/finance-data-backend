from rest_framework import viewsets, request, response, status, views, permissions
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from users.permissions import IsAdmin, IsAnalyst, IsViewer, RoleChoice
from .services import FinanceService

class FinancialRecordViewSet(viewsets.ModelViewSet):
    queryset = FinancialRecord.objects.all()
    serializer_class = FinancialRecordSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['category', 'type', 'date']
    search_fields = ['category', 'description']

    def get_queryset(self):
        # Viewers can only see records, maybe a limit?
        # The prompt says: "Viewer -> Only read limited data".
        qs = super().get_queryset().filter(is_deleted=False)
        return qs

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        elif self.action in ['list', 'retrieve']:
            return [IsViewer()]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.soft_delete()
        return response.Response(status=status.HTTP_204_NO_CONTENT)

class DashboardSummaryView(views.APIView):
    permission_classes = [IsAnalyst | IsAdmin]

    def get(self, request):
        data = FinanceService.get_dashboard_summary()
        return response.Response(data)

class DashboardCategoryWiseView(views.APIView):
    permission_classes = [IsAnalyst | IsAdmin]

    def get(self, request):
        data = FinanceService.get_category_wise_expenses()
        return response.Response(data)

class DashboardTrendsView(views.APIView):
    permission_classes = [IsAnalyst | IsAdmin]

    def get(self, request):
        data = FinanceService.get_trends()
        return response.Response(data)

class DashboardRecentView(views.APIView):
    permission_classes = [IsAnalyst | IsAdmin]

    def get(self, request):
        records = FinancialRecord.objects.filter(is_deleted=False).order_by('-created_at')[:5]
        serializer = FinancialRecordSerializer(records, many=True)
        return response.Response(serializer.data)

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FinancialRecordViewSet, DashboardSummaryView, DashboardCategoryWiseView, DashboardTrendsView, DashboardRecentView

router = DefaultRouter()
router.register(r'records', FinancialRecordViewSet, basename='records')

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/summary/', DashboardSummaryView.as_view(), name='dashboard_summary'),
    path('dashboard/category-wise/', DashboardCategoryWiseView.as_view(), name='dashboard_category_wise'),
    path('dashboard/trends/', DashboardTrendsView.as_view(), name='dashboard_trends'),
    path('dashboard/recent/', DashboardRecentView.as_view(), name='dashboard_recent'),
]

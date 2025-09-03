from django.urls import path
from .views import ExportDashboardView, ExporterPurchasedView, CreatePackageView, CompanyLogoutView

urlpatterns = [
    path('dashboard/info/', ExportDashboardView.as_view(), name='export_dashboard_info'),
    path('dashboard/purchased/', ExporterPurchasedView.as_view(), name='export_dashboard_purchased'),
    path('dashboard/create-product-package/', CreatePackageView.as_view(), name='export_dashboard_create_product_package'),
    path('dashboard/logout/', CompanyLogoutView.as_view(), name='export_dashboard_company_logout'),
]
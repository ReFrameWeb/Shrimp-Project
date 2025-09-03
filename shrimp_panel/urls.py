from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/info/", views.ShrimpDashboardView.as_view(), name="shrimp_dashboard_info"),
    path("dashboard/add_product/", views.AddProductView.as_view(), name="shrimp_dashboard_add_product"),
    path('dashboard/products/', views.RegisteredProductsView.as_view(), name='shrimp_dashboard_registered_products'),
    path('dashboard/edit-product/<int:product_id>/', views.EditProductView.as_view(), name='shrimp_dashboard_edit_product'),
    path('dashboard/delete-product/<int:product_id>/', views.DeleteProductView.as_view(), name='shrimp_dashboard_delete_product'),

    path('dashboard/requests/', views.RequestsListView.as_view(), name='shrimp_dashboard_requests_list'),
    path('dashboard/request/confirm/<int:pk>/', views.confirm_request, name='shrimp_dashboard_request_confirm'),
    path('dashboard/request/reject/<int:pk>/', views.reject_request, name='shrimp_dashboard_request_reject'),
    path('dashboard/request/delete/<int:pk>/', views.delete_request, name='shrimp_dashboard_request_delete'),

    path("dashboard/logout/", views.CompanyLogoutView.as_view(), name="shrimp_dashboard_company_logout"),
]

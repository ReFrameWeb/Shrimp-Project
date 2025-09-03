from django.contrib import admin
from django.urls import path
from . import views 

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('product/', views.ProductView.as_view(), name='product'),
    path('request-product/<int:product_id>/', views.RequestProductView.as_view(), name='request_product'),
    path('company/', views.CompanyView.as_view(), name='company'),
]
from django.urls import path
from .views import CompanyRegisterView, CompanyLoginView

urlpatterns = [
    path("register/", CompanyRegisterView.as_view(), name="register"),
    path("login/", CompanyLoginView.as_view(), name="login"),
]

from django import forms
from .models import ShrimpFarmingCompany, ExportingCompany

# Base form with common fields
class BaseCompanyForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        fields = ["company_name", "ceo_name", "location", "address", "logo", "phone_number", "password"]

# Shrimp company registration form
class ShrimpFarmingCompanyForm(BaseCompanyForm):
    class Meta(BaseCompanyForm.Meta):
        model = ShrimpFarmingCompany

# Exporting company registration form
class ExportingCompanyForm(BaseCompanyForm):
    class Meta(BaseCompanyForm.Meta):
        model = ExportingCompany

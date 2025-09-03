from django import forms
from .models import ShrimpProduct
from authentication.models import ShrimpFarmingCompany  

from django import forms

class CompanyEditForm(forms.Form):
    name = forms.CharField(max_length=255, label="نام شرکت", widget=forms.TextInput(attrs={'class': 'form-control', 'disabled': True}))
    manager_name = forms.CharField(max_length=255, label="نام مدیرعامل", widget=forms.TextInput(attrs={'class': 'form-control', 'disabled': True}))
    city = forms.CharField(max_length=255, label="شهر محل فعالیت", widget=forms.TextInput(attrs={'class': 'form-control', 'disabled': True}))
    phone = forms.CharField(max_length=15, label="شماره تلفن", widget=forms.TextInput(attrs={'class': 'form-control', 'disabled': True}))
    address = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'disabled': True, 'rows': 3}), label="آدرس دقیق")
    logo = forms.ImageField(required=False, label="تغییر لوگوی شرکت", widget=forms.FileInput(attrs={'class': 'form-control', 'disabled': True}))
    
from django import forms
from .models import ShrimpProduct

class ShrimpProductForm(forms.ModelForm):
    class Meta:
        model = ShrimpProduct
        fields = ['product_name', 'weight', 'shrimp_type', 'price']
        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: میگو ببری درجه یک'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'مثال: 500'}),
            'shrimp_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: ببری'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'مثال: 250000'}),
        }



from django import forms
from django.core.exceptions import ValidationError
from .models import RequestsProduct, ShrimpProduct

class RequestsProductForm(forms.ModelForm):
    """
    فرم سفارشی برای مدل RequestsProduct که support_code را محدود به کدهای ثبت شده در ShrimpProduct می‌کند.
    """
    support_code = forms.CharField(
        label="کد پشتیبانی محصول",
        help_text="لطفاً یک کد پشتیبانی معتبر وارد کنید."
    )

    def clean_support_code(self):
        support_code = self.cleaned_data['support_code']
        if not ShrimpProduct.objects.filter(support_code=support_code).exists():
            raise ValidationError("کد پشتیبانی وارد شده معتبر نیست.")
        return support_code

    class Meta:
        model = RequestsProduct
        fields = '__all__'
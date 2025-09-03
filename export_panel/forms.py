from django import forms

class CompanyEditForm(forms.Form):
    name = forms.CharField(label='نام شرکت')
    manager_name = forms.CharField(label='نام مدیرعامل')
    city = forms.CharField(label='شهر')
    phone = forms.CharField(label='شماره تلفن')
    address = forms.CharField(label='آدرس', widget=forms.Textarea)
    logo = forms.ImageField(label='لوگو شرکت', required=False)
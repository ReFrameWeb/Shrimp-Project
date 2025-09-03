import uuid
from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from django.urls import path
from django.shortcuts import redirect
from .models import ShrimpProduct, RequestsProduct
from authentication.models import ShrimpFarmingCompany, ExportingCompany

@admin.register(ShrimpProduct)
class ShrimpProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'company', 'weight', 'shrimp_type', 'price', 'support_code', 'created_at')
    list_filter = ('company', 'shrimp_type', 'created_at')
    search_fields = ('product_name', 'company__company_name', 'support_code')
    ordering = ('-created_at',)
    readonly_fields = ('support_code', 'created_at')
    fieldsets = (
        (None, {
            'fields': ('company', 'product_name', 'weight', 'shrimp_type', 'price')
        }),
        ('اطلاعات سیستم', {
            'fields': ('support_code', 'created_at'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        if not obj.support_code:
            obj.support_code = str(uuid.uuid4())[:8]
        super().save_model(request, obj, form, change)


from django.contrib import admin
from .models import RequestsProduct
from .forms import RequestsProductForm

@admin.register(RequestsProduct)
class RequestsProductAdmin(admin.ModelAdmin):
    """
    کلاس ادمین برای مدیریت درخواست‌های محصول.
    """
    form = RequestsProductForm  # استفاده از فرم سفارشی
    list_display = (
        'support_code',
        'buyer_company_name',
        'product_name',
        'weight',
        'operation_date',
        'owner_company_name',
    )
    list_filter = (
        'operation_date',
        'buyer_company',
        'owner_company',
    )
    search_fields = (
        'support_code',
        'buyer_company__company_name',
        'product__product_name',
        'owner_company__company_name',
    )
    readonly_fields = (
        'operation_date',
    )
    autocomplete_fields = (
        'buyer_company',
        'product',
        'owner_company',
    )

    def save_model(self, request, obj, form, change):
        """
        ذخیره مدل با اطمینان از معتبر بودن support_code.
        """
        obj.support_code = form.cleaned_data['support_code']
        super().save_model(request, obj, form, change)

    def buyer_company_name(self, obj):
        """
        نمایش نام شرکت خریدار در لیست.
        """
        return obj.buyer_company.company_name
    buyer_company_name.short_description = 'شرکت خریدار'

    def product_name(self, obj):
        """
        نمایش نام محصول در لیست.
        """
        return obj.product.product_name
    product_name.short_description = 'نام محصول'

    def weight(self, obj):
        """
        نمایش وزن محصول در لیست.
        """
        return obj.product.weight
    weight.short_description = 'وزن محصول (کیلوگرم)'

    def owner_company_name(self, obj):
        """
        نمایش نام شرکت صاحب محصول در لیست.
        """
        return obj.owner_company.company_name
    owner_company_name.short_description = 'شرکت صاحب محصول'
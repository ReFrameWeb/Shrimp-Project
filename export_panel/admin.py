from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe

# Import models from the correct apps
from authentication.models import ShrimpFarmingCompany, ExportingCompany
from shrimp_panel.models import ShrimpProduct
from .models import ProductPackage

@admin.register(ProductPackage)
class ProductPackageAdmin(admin.ModelAdmin):
    list_display = [
        'batch_number', 
        'product_name', 
        'shrimp_type', 
        'farming_company_name',
        'exporting_company_name',
        'package_weight',
        'total_product_weight',
        'production_date',
        'expiration_date',
        'qr_code_preview',
        'created_at'
    ]
    
    list_filter = [
        'production_date',
        'expiration_date',
        'farming_company',
        'exporting_company',
        'shrimp_product__shrimp_type',
        'created_at'
    ]
    
    search_fields = [
        'batch_number',
        'shrimp_product__product_name',
        'shrimp_product__support_code',
        'farming_company__company_name',
        'exporting_company__company_name'
    ]
    
    readonly_fields = [
        'batch_number',
        'qr_code_preview_large',
        'created_at',
        'updated_at',
        'product_details',
        'company_details',
        'total_product_weight_readonly'
    ]
    
    fieldsets = (
        ('اطلاعات پایه', {
            'fields': (
                'batch_number',
                'shrimp_product',
                'package_weight',
                'total_product_weight_readonly',
            )
        }),
        ('تاریخ‌ها', {
            'fields': (
                'production_date',
                'expiration_date',
            )
        }),
        ('شرکت‌ها', {
            'fields': (
                'farming_company',
                'exporting_company',
            )
        }),
        ('QR Code', {
            'fields': (
                'qr_code_preview_large',
                'qr_code',
            )
        }),
        ('جزئیات محصول', {
            'fields': ('product_details',),
            'classes': ('collapse',)
        }),
        ('جزئیات شرکت‌ها', {
            'fields': ('company_details',),
            'classes': ('collapse',)
        }),
        ('تاریخ‌های سیستمی', {
            'fields': (
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',)
        }),
    )
    
    def product_name(self, obj):
        return obj.shrimp_product.product_name
    product_name.short_description = 'نام محصول'
    product_name.admin_order_field = 'shrimp_product__product_name'
    
    def shrimp_type(self, obj):
        return obj.shrimp_product.shrimp_type
    shrimp_type.short_description = 'نوع میگو'
    shrimp_type.admin_order_field = 'shrimp_product__shrimp_type'
    
    def total_product_weight(self, obj):
        return f"{obj.shrimp_product.weight} Kg"
    total_product_weight.short_description = 'وزن کل محصول'
    total_product_weight.admin_order_field = 'shrimp_product__weight'
    
    def total_product_weight_readonly(self, obj):
        return f"{obj.shrimp_product.weight} Kg"
    total_product_weight_readonly.short_description = 'وزن کل محصول'
    
    def farming_company_name(self, obj):
        return obj.farming_company.company_name
    farming_company_name.short_description = 'شرکت پرورش‌دهنده'
    farming_company_name.admin_order_field = 'farming_company__company_name'
    
    def exporting_company_name(self, obj):
        return obj.exporting_company.company_name
    exporting_company_name.short_description = 'شرکت صادرکننده'
    exporting_company_name.admin_order_field = 'exporting_company__company_name'
    
    def qr_code_preview(self, obj):
        if obj.qr_code:
            return format_html(
                '<img src="{}" width="50" height="50" style="border: 1px solid #ddd; border-radius: 4px; padding: 2px;" />',
                obj.qr_code.url
            )
        return "هنوز تولید نشده"
    qr_code_preview.short_description = 'QR Code'
    
    def qr_code_preview_large(self, obj):
        if obj.qr_code:
            return format_html(
                '<div class="qr-code-container">'
                '<img src="{}" width="200" height="200" style="border: 1px solid #ddd; border-radius: 4px; padding: 5px;" />'
                '<p style="margin-top: 10px; font-size: 12px;">کد بچ: {}</p>'
                '</div>',
                obj.qr_code.url, obj.batch_number
            )
        return "QR Code پس از ذخیره تولید می‌شود"
    qr_code_preview_large.short_description = 'پیش‌نمایش QR Code'
    
    def product_details(self, obj):
        details = f"""
        <div style="font-family: system-ui, sans-serif;">
            <table style="width:100%; border-collapse: collapse; margin: 10px 0;">
                <tr style="background-color: #f8f9fa;">
                    <th style="border: 1px solid #ddd; padding: 8px; text-align: right; font-weight: bold;">ویژگی</th>
                    <th style="border: 1px solid #ddd; padding: 8px; text-align: right; font-weight: bold;">مقدار</th>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">نام محصول</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">{obj.shrimp_product.product_name}</td>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">نوع میگو</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">{obj.shrimp_product.shrimp_type}</td>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">وزن کل محصول</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">{obj.shrimp_product.weight} Kg</td>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">قیمت</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">{obj.shrimp_product.price} واحد</td>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">کد پشتیبانی</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">{obj.shrimp_product.support_code}</td>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">وزن هر بسته</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">{obj.package_weight} Kg</td>
                </tr>
            </table>
        </div>
        """
        return mark_safe(details)
    product_details.short_description = 'جزئیات کامل محصول'
    
    def company_details(self, obj):
        details = f"""
        <div style="font-family: system-ui, sans-serif;">
            <table style="width:100%; border-collapse: collapse; margin: 10px 0;">
                <tr style="background-color: #f8f9fa;">
                    <th style="border: 1px solid #ddd; padding: 8px; text-align: right; font-weight: bold;">شرکت</th>
                    <th style="border: 1px solid #ddd; padding: 8px; text-align: right; font-weight: bold;">جزئیات</th>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right; vertical-align: top;">پرورش‌دهنده</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">
                        <strong>{obj.farming_company.company_name}</strong><br>
                        مدیر: {obj.farming_company.ceo_name}<br>
                        موقعیت: {obj.farming_company.location}<br>
                        تلفن: {obj.farming_company.phone_number}
                    </td>
                </tr>
                <tr>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right; vertical-align: top;">صادرکننده</td>
                    <td style="border: 1px solid #ddd; padding: 8px; text-align: right;">
                        <strong>{obj.exporting_company.company_name}</strong><br>
                        مدیر: {obj.exporting_company.ceo_name}<br>
                        موقعیت: {obj.exporting_company.location}<br>
                        تلفن: {obj.exporting_company.phone_number}
                    </td>
                </tr>
            </table>
        </div>
        """
        return mark_safe(details)
    company_details.short_description = 'جزئیات شرکت‌ها'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'shrimp_product',
            'farming_company',
            'exporting_company'
        )
    
    actions = ['generate_qr_codes']
    
    def generate_qr_codes(self, request, queryset):
        for package in queryset:
            package.generate_qr_code()
        self.message_user(request, f"QR Code برای {queryset.count()} بسته تولید شد.")
    generate_qr_codes.short_description = "تولید QR Code برای بسته‌های انتخاب شده"
    
    list_per_page = 25
    
    # متد برای اضافه کردن استایل‌های inline
    def changeform_view(self, request, object_id=None, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['inline_style'] = """
        <style>
            .field-product_details table, 
            .field-company_details table {
                width: 100%;
                border-collapse: collapse;
                margin: 10px 0;
                font-family: system-ui, sans-serif;
            }
            
            .field-product_details th, 
            .field-product_details td, 
            .field-company_details th, 
            .field-company_details td {
                border: 1px solid #ddd;
                padding: 8px;
                text-align: right;
            }
            
            .field-product_details th, 
            .field-company_details th {
                background-color: #f8f9fa;
                font-weight: bold;
            }
            
            .qr-code-container {
                text-align: center;
                margin: 15px 0;
                padding: 10px;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
                background-color: #fafafa;
            }
            
            /* بهبود ظاهر در موبایل */
            @media (max-width: 768px) {
                .field-product_details table,
                .field-company_details table {
                    font-size: 12px;
                }
                
                .qr-code-container img {
                    width: 150px;
                    height: 150px;
                }
            }
        </style>
        """
        return super().changeform_view(request, object_id, form_url, extra_context)
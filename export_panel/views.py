from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from authentication.models import ExportingCompany
from .forms import CompanyEditForm
from shrimp_panel.models import ShrimpProduct
from decimal import Decimal
from django.db import transaction
from .models import ProductPackage
from django.utils import timezone
from shrimp_panel.models import RequestsProduct
from django.conf import settings

class ExportDashboardView(View):
    template_name = "admin/Export Panel/Compnay Info.html"

    def get_company_from_session(self, request):
        """دریافت شرکت از session"""
        company_id = request.session.get('company_id')
        company_type = request.session.get('company_type')
        
        if company_id and company_type == 'export':
            try:
                return ExportingCompany.objects.get(id=company_id)
            except ExportingCompany.DoesNotExist:
                return None
        return None

    def get(self, request):
        # دریافت شرکت از session
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        # مقداردهی اولیه فرم با داده‌های شرکت
        initial_data = {
            'name': company.company_name,
            'manager_name': company.ceo_name,
            'city': company.location,
            'phone': company.phone_number,
            'address': company.address,
        }
        
        company_form = CompanyEditForm(initial=initial_data)
        
        # مسیر پیش‌فرض لوگو
        default_logo_url = f"{settings.STATIC_URL}Static Home/images/logo-sample-2.png"
        
        return render(request, self.template_name, {
            "company": company,
            "company_form": company_form,
            "default_logo_url": default_logo_url
        })

    def post(self, request):
        # دریافت شرکت از session
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        if "edit_company" in request.POST:
            # آپدیت اطلاعات شرکت
            company.company_name = request.POST.get('name')
            company.ceo_name = request.POST.get('manager_name')
            company.location = request.POST.get('city')
            company.phone_number = request.POST.get('phone')
            company.address = request.POST.get('address')
            
            # مدیریت آپلود لوگو
            if 'logo' in request.FILES:
                company.logo = request.FILES['logo']
            
            company.save()
            messages.success(request, "اطلاعات شرکت با موفقیت ویرایش شد.")
        
        return redirect("export_dashboard_info")


class ExporterPurchasedView(View):
    template_name = 'admin/Export Panel/Company Purchased.html'

    def get(self, request):
        # دریافت شرکت صادرکننده از session
        company_id = request.session.get('company_id')
        if not company_id:
            return redirect('login')

        try:
            company = ExportingCompany.objects.get(id=company_id)
        except ExportingCompany.DoesNotExist:
            return redirect('login')

        # دریافت درخواست‌های تایید شده
        approved_requests = RequestsProduct.objects.filter(
            buyer_company=company,
            status='approved'
        ).select_related('product', 'owner_company')

        return render(request, self.template_name, {
            'approved_requests': approved_requests,
            'company': company,
            'company_logo': company.logo.url if company.logo else None  # اضافه کردن لوگوی شرکت به context
        })
    


from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from decimal import Decimal
from authentication.models import ExportingCompany
from shrimp_panel.models import ShrimpProduct, RequestsProduct
from .models import ProductPackage

class CreatePackageView(View):
    template_name = 'admin/Export Panel/Company QR Code.html'

    def get_company_from_session(self, request):
        company_id = request.session.get('company_id')
        company_type = request.session.get('company_type')
        
        if company_id and company_type == 'export':
            try:
                return ExportingCompany.objects.get(id=company_id)
            except ExportingCompany.DoesNotExist:
                return None
        return None

    def get(self, request):
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        purchased_products = ShrimpProduct.objects.filter(
            requests__buyer_company=company,
            requests__status='approved'
        ).distinct()
        
        return render(request, self.template_name, {
            'purchased_products': purchased_products,
            'show_results': False,
            'company_logo': company.logo.url if company.logo else None  # لوگوی شرکت
        })

    def post(self, request):
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        shrimp_product_id = request.POST.get('shrimp_product')
        
        try:
            package_weight = Decimal(request.POST.get('package_weight'))
            package_count = int(request.POST.get('package_count'))
            
            shrimp_product = ShrimpProduct.objects.get(id=shrimp_product_id)
            
            total_weight_needed = package_weight * Decimal(package_count)
            
            if total_weight_needed > shrimp_product.weight:
                messages.error(request, f"موجودی محصول کافی نیست. موجودی فعلی: {shrimp_product.weight} Kg")
                return redirect('export_dashboard_create_product_package')
            
            original_weight = shrimp_product.weight
            
            # ایجاد یک بسته
            with transaction.atomic():
                package = ProductPackage.objects.create(
                    shrimp_product=shrimp_product,
                    farming_company=shrimp_product.company,
                    exporting_company=company,
                    package_weight=package_weight,
                    quantity=package_count,
                    production_date=timezone.now().date(),
                    expiration_date=timezone.now().date() + timezone.timedelta(days=365)
                )
                
                # به‌روزرسانی وزن محصول
                shrimp_product.weight -= total_weight_needed
                shrimp_product.save()
            
            remaining_weight = shrimp_product.weight
            
            # ارسال اطلاعات بسته به قالب
            return render(request, self.template_name, {
                'show_results': True,
                'package': package,
                'package_count': package_count,
                'package_weight': package_weight,
                'total_weight': total_weight_needed,
                'original_weight': original_weight,
                'remaining_weight': remaining_weight,
                'purchased_products': ShrimpProduct.objects.filter(
                    requests__buyer_company=company,
                    requests__status='approved'
                ).distinct(),
                'company_logo': company.logo.url if company.logo else None  # لوگوی شرکت
            })
            
        except ShrimpProduct.DoesNotExist:
            messages.error(request, "محصول انتخاب شده یافت نشد.")
            return redirect('export_dashboard_create_product_package')
        except ValueError:
            messages.error(request, "مقادیر وارد شده نامعتبر هستند.")
            return redirect('export_dashboard_create_product_package')
        except Exception as e:
            messages.error(request, f"خطا در ایجاد بسته‌ها: {str(e)}")
            return redirect('export_dashboard_create_product_package')
        
class CompanyLogoutView(View):
    def get(self, request):
        # پاک کردن session
        request.session.flush()
        messages.success(request, "با موفقیت از سیستم خارج شدید.")
        return redirect('login')
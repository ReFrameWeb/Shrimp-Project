from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.http import JsonResponse
from django.contrib import messages
from django.http import HttpResponse
from authentication.models import ShrimpFarmingCompany  
from .models import ShrimpProduct, RequestsProduct
from .forms import CompanyEditForm
from django.views.generic import ListView
from django.views.generic.edit import DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from .forms import ShrimpProductForm
from django.http import HttpResponse
from authentication.models import ShrimpFarmingCompany  
from .forms import CompanyEditForm

class ShrimpDashboardView(View):
    template_name = "admin/Shrimp Panel/Compnay Info.html"

    def get_company_from_session(self, request):
        """دریافت شرکت از session"""
        company_id = request.session.get('company_id')
        company_type = request.session.get('company_type')
        
        if company_id and company_type == 'shrimp':
            try:
                return ShrimpFarmingCompany.objects.get(id=company_id)
            except ShrimpFarmingCompany.DoesNotExist:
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
        
        return render(request, self.template_name, {
            "company": company,
            "company_form": company_form
        })

    def post(self, request):
        # دریافت شرکت از session
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('company_login')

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

        return redirect("shrimp_dashboard_info")
    

class AddProductView(View):
    template_name = "admin/Shrimp Panel/Add Product.html"

    def get_company_from_session(self, request):
        """دریافت شرکت از session"""
        company_id = request.session.get('company_id')
        company_type = request.session.get('company_type')
        
        if company_id and company_type == 'shrimp':
            try:
                return ShrimpFarmingCompany.objects.get(id=company_id)
            except ShrimpFarmingCompany.DoesNotExist:
                return None
        return None

    def get(self, request):
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        form = ShrimpProductForm()
        return render(request, self.template_name, {
            'form': form,
            'company_logo': company.logo.url if company.logo else None  # اضافه کردن لوگو به Kontext
        })

    def post(self, request):
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        form = ShrimpProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.company = company
            product.save()
            messages.success(request, "محصول با موفقیت ثبت شد.")
            return redirect('shrimp_dashboard_add_product')
        else:
            messages.error(request, "ثبت محصول با خطا مواجه شد. لطفاً مجدداً تلاش کنید.")
            return render(request, self.template_name, {
                'form': form,
                'company_logo': company.logo.url if company.logo else None  # اضافه کردن لوگو به Kontext
            })
        

class EditProductView(View):
    def post(self, request, product_id):
        product = get_object_or_404(ShrimpProduct, id=product_id)
        product.product_name = request.POST.get('product_name')
        product.weight = request.POST.get('weight')
        product.price = request.POST.get('price')
        product.save()
        return JsonResponse({'status': 'success'})

class DeleteProductView(View):
    def post(self, request, product_id):
        product = get_object_or_404(ShrimpProduct, id=product_id)
        product.delete()
        return JsonResponse({'status': 'success'})

class RegisteredProductsView(View):
    template_name = "admin/Shrimp Panel/Product List.html"

    def get_company_from_session(self, request):
        company_id = request.session.get('company_id')
        company_type = request.session.get('company_type')
        
        if company_id and company_type == 'shrimp':
            try:
                return ShrimpFarmingCompany.objects.get(id=company_id)
            except ShrimpFarmingCompany.DoesNotExist:
                return None
        return None

    def get(self, request):
        company = self.get_company_from_session(request)
        
        if not company:
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('login')
        
        products = ShrimpProduct.objects.filter(company=company)
        return render(request, self.template_name, {
            'products': products,
            'company_logo': company.logo.url if company.logo else None  # اضافه کردن لوگو به Kontext
        })



class RequestsListView(View):
    """نمایش لیست درخواست‌های شرکت پرورش میگو"""
    template_name = "admin/Shrimp Panel/Requests Product.html"
    context_object_name = 'requests'

    def get(self, request, *args, **kwargs):
        # اطمینان حاصل کنید که کاربر لاگین کرده و شرکت در session وجود دارد
        if not request.session.get('company_id') or request.session.get('company_type') != 'shrimp':
            messages.error(request, "لطفاً ابتدا وارد سیستم شوید.")
            return redirect('/accounts/login/')  # آدرس صفحه لاگین

        # دریافت شرکت از session
        company_id = request.session.get('company_id')
        if not company_id:
            messages.error(request, "شرکت انتخاب نشده است.")
            return redirect('/accounts/login/')

        farming_company = get_object_or_404(ShrimpFarmingCompany, id=company_id)

        # فیلتر کردن درخواست‌های مربوط به این شرکت
        requests = RequestsProduct.objects.filter(owner_company=farming_company).order_by('-operation_date')

        return render(request, self.template_name, {
            'requests': requests,
            'company_logo': farming_company.logo.url if farming_company.logo else None  # ارسال عکس شرکت به قالب
        })

def update_request_status(request, pk, status):
    """تغییر وضعیت درخواست (AJAX)"""
    if request.method == 'POST':
        # پیدا کردن شرکت بر اساس session
        company_id = request.session.get('company_id')  # تغییر نام کلید session
        if not company_id:
            return JsonResponse({'status': 'error', 'message': 'شرکت انتخاب نشده است.'})

        farming_company = get_object_or_404(ShrimpFarmingCompany, id=company_id)

        # پیدا کردن درخواست مربوطه
        request_obj = get_object_or_404(
            RequestsProduct,
            pk=pk,
            owner_company=farming_company
        )

        # تغییر وضعیت درخواست
        request_obj.status = status
        request_obj.save()

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success', 'message': 'وضعیت درخواست با موفقیت تغییر یافت.'})
        else:
            messages.success(request, 'وضعیت درخواست با موفقیت تغییر یافت.')
            return redirect('shrimp_dashboard_requests_list')

    return JsonResponse({'status': 'error', 'message': 'درخواست نامعتبر است.'})

def confirm_request(request, pk):
    """تایید درخواست"""
    return update_request_status(request, pk, 'approved')

def reject_request(request, pk):
    """لغو درخواست"""
    return update_request_status(request, pk, 'rejected')

def delete_request(request, pk):
    """حذف درخواست (برای درخواست‌های تایید شده و لغو شده)"""
    if request.method == 'POST':
        # پیدا کردن شرکت بر اساس session
        company_id = request.session.get('company_id')  # تغییر نام کلید session
        if not company_id:
            messages.error(request, 'شرکت انتخاب نشده است.')
            return redirect('shrimp_dashboard_requests_list')

        farming_company = get_object_or_404(ShrimpFarmingCompany, id=company_id)

        # پیدا کردن درخواست مربوطه
        request_obj = get_object_or_404(
            RequestsProduct,
            pk=pk,
            owner_company=farming_company
        )

        # حذف درخواست (هم برای تایید شده و هم لغو شده)
        request_obj.delete()
        messages.success(request, 'درخواست با موفقیت حذف شد.')

        return redirect('shrimp_dashboard_requests_list')

    messages.error(request, 'درخواست نامعتبر است.')
    return redirect('shrimp_dashboard_requests_list')
    

    
# ویو برای خروج از سیستم
class CompanyLogoutView(View):
    def get(self, request):
        # پاک کردن session
        request.session.flush()
        messages.success(request, "با موفقیت از سیستم خارج شدید.")
        return redirect('login')
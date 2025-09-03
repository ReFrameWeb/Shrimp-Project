from django.views import View
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .forms import ShrimpFarmingCompanyForm, ExportingCompanyForm
from .models import ShrimpFarmingCompany, ExportingCompany

class CompanyRegisterView(View):
    template_name = "auth/register.html"

    def get(self, request):
        """Show both forms in a single page"""
        return render(request, self.template_name)

    def post(self, request):
        """Handle submission from either ShrimpFarmingCompany form or ExportingCompany form"""
        if "shrimp_submit" in request.POST:
            form = ShrimpFarmingCompanyForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "✅ شرکت پرورش میگو با موفقیت ثبت شد")
                return redirect('register') 
            else:
                messages.error(request, "❌ خطا در ثبت اطلاعات. لطفاً موارد را بررسی کنید.")
                return render(request, self.template_name, {'shrimp_form': form})

        elif "export_submit" in request.POST:
            form = ExportingCompanyForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "✅ شرکت صادرکننده میگو با موفقیت ثبت شد")
                return redirect('register')  
            else:
                messages.error(request, "❌ خطا در ثبت اطلاعات. لطفاً موارد را بررسی کنید.")
                return render(request, self.template_name, {'export_form': form})

        messages.error(request, "❌ هیچ فرمی ارسال نشده است")
        return redirect('register')  




class CompanyLoginView(View):
    template_name = "auth/login.html"

    def get(self, request):
        next_url = request.GET.get('next', None)
        if next_url:
            request.session['next_url'] = next_url  # ذخیره next_url در session
        return render(request, self.template_name)

    def post(self, request):
        phone_number = request.POST.get("phone_number")
        password = request.POST.get("password")
        login_type = request.POST.get("login_type")
        
        print(f"Phone: {phone_number}, Password: {password}, Type: {login_type}")
        
        if login_type == "shrimp":
            company = ShrimpFarmingCompany.objects.filter(phone_number=phone_number, password=password).first()
            if company:
                # ذخیره اطلاعات شرکت در session
                request.session['company_id'] = company.id
                request.session['company_type'] = 'shrimp'
                request.session['company_name'] = company.company_name
                return redirect("shrimp_dashboard_info")  # بدون company_id
        elif login_type == "export":
            company = ExportingCompany.objects.filter(phone_number=phone_number, password=password).first()
            if company:
                request.session['company_id'] = company.id
                request.session['company_type'] = 'export'
                request.session['company_name'] = company.company_name
                return redirect("export_dashboard_info")  # بدون company_id
        
        print("Shrimp companies:", ShrimpFarmingCompany.objects.all().values('phone_number', 'password'))
        print("Export companies:", ExportingCompany.objects.all().values('phone_number', 'password'))
        
        return HttpResponse("❌ شماره تلفن یا رمز عبور اشتباه است")
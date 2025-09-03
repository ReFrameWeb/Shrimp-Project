from django.views.generic import TemplateView
from authentication.models import ShrimpFarmingCompany
from shrimp_panel.models import ShrimpProduct, RequestsProduct
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.views import View
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from authentication.models import ExportingCompany

class HomeView(TemplateView):
    """
    Class-based view for rendering the home page.
    Inherits from TemplateView to simply render a template.
    """
    template_name = 'page/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # بررسی وضعیت لاگین کاربر از طریق session
        company_type = self.request.session.get('company_type')
        company_id = self.request.session.get('company_id')
        
        # اضافه کردن اطلاعات به context
        context['is_logged_in'] = company_type and company_id
        context['company_type'] = company_type
        
        return context

class ProductView(TemplateView):
    template_name = 'page/Product.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = ShrimpProduct.objects.all().select_related('company')
        
        # بررسی وضعیت لاگین و نوع شرکت از طریق session
        company_type = self.request.session.get('company_type')
        company_id = self.request.session.get('company_id')
        
        # اضافه کردن متغیرهای مورد نیاز برای تمپلیت
        context['is_logged_in'] = company_type and company_id
        context['company_type'] = company_type
        
        # اگر کاربر لاگین کرده و شرکت صادرکننده است
        if company_type == 'export' and company_id:
            try:
                buyer_company = ExportingCompany.objects.get(id=company_id)
                # دریافت درخواست‌های pending
                pending_requests = RequestsProduct.objects.filter(
                    buyer_company=buyer_company,
                    status='pending'
                ).values_list('product_id', flat=True)
                
                context['pending_requests'] = list(pending_requests)
                context['is_export_company'] = True
            except ExportingCompany.DoesNotExist:
                context['pending_requests'] = []
                context['is_export_company'] = False
        else:
            context['pending_requests'] = []
            context['is_export_company'] = False
            
        return context
    
class RequestProductView(View):
    """
    ویو برای ایجاد درخواست خرید محصول توسط شرکت صادرکننده
    """

    def post(self, request, product_id):
        # بررسی اینکه کاربر یک شرکت صادرکننده است از طریق session
        company_type = request.session.get('company_type')
        company_id = request.session.get('company_id')

        if company_type != 'export' or not company_id:
            messages.error(request, '❌ فقط شرکت‌های صادرکننده می‌توانند درخواست خرید ثبت کنند.')
            return redirect('product')

        try:
            buyer_company = ExportingCompany.objects.get(id=company_id)
        except ExportingCompany.DoesNotExist:
            messages.error(request, 'شرکت صادرکننده یافت نشد.')
            return redirect('product')

        # دریافت محصول
        product = get_object_or_404(ShrimpProduct, id=product_id)

        # ایجاد درخواست
        RequestsProduct.objects.create(
            buyer_company=buyer_company,
            product=product,
            owner_company=product.company,
            support_code=product.support_code,
            status='pending'
        )

        messages.success(request, '✅ درخواست خرید شما با موفقیت ثبت شد.')
        return redirect('product')

class CompanyView(TemplateView):
    """
    Class-based view for rendering the company page.
    Inherits from TemplateView to simply render a template.
    """
    template_name = 'page/Company.html'

    def get_context_data(self, **kwargs):
        """
        Add companies to the context.
        """
        context = super().get_context_data(**kwargs)
        context['companies'] = ShrimpFarmingCompany.objects.all()
        
        # بررسی وضعیت لاگین کاربر از طریق session
        company_type = self.request.session.get('company_type')
        company_id = self.request.session.get('company_id')
        
        # اضافه کردن اطلاعات به context
        context['is_logged_in'] = company_type and company_id
        context['company_type'] = company_type
        
        return context
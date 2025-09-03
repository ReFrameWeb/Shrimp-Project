import uuid
from django.db import models
from authentication.models import ShrimpFarmingCompany, ExportingCompany

class ShrimpProduct(models.Model):
    company = models.ForeignKey(ShrimpFarmingCompany, on_delete=models.CASCADE, related_name="products")
    product_name = models.CharField(max_length=255, verbose_name="Product Name")
    weight = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Weight (Kg)")
    shrimp_type = models.CharField(max_length=255, verbose_name="Shrimp Type")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Price")
    support_code = models.CharField(max_length=50, unique=True, editable=False, verbose_name="Support Code")
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.support_code:
            self.support_code = str(uuid.uuid4())[:8]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product_name} ({self.support_code})"
    

from django.db import models

# models.py
class RequestsProduct(models.Model):
    STATUS_CHOICES = (
        ('pending', 'در انتظار'),
        ('approved', 'تایید شده'),
        ('rejected', 'لغو شده'),
    )
    
    support_code = models.CharField(max_length=50, verbose_name="کد پشتیبانی محصول")
    buyer_company = models.ForeignKey(
        ExportingCompany, 
        on_delete=models.CASCADE, 
        related_name="requests",
        verbose_name="شرکت خریدار (صادرکننده)"
    )
    product = models.ForeignKey(
        ShrimpProduct, 
        on_delete=models.CASCADE, 
        related_name="requests",
        verbose_name="محصول مورد درخواست"
    )
    operation_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ عملیات")
    owner_company = models.ForeignKey(
        ShrimpFarmingCompany, 
        on_delete=models.CASCADE, 
        related_name="owned_requests",
        verbose_name="شرکت صاحب محصول"
    )
    status = models.CharField(
        max_length=10, 
        choices=STATUS_CHOICES, 
        default='pending',
        verbose_name="وضعیت درخواست"
    )

    class Meta:
        verbose_name = "درخواست محصول"
        verbose_name_plural = "درخواست‌های محصول"
        

    def __str__(self):
        return f"درخواست {self.product.product_name} از {self.buyer_company.company_name}"

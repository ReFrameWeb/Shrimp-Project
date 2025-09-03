import os
import qrcode
import uuid
from io import BytesIO
from django.core.files.base import ContentFile
from django.db import models
from django.utils import timezone
from decimal import Decimal
from authentication.models import ShrimpFarmingCompany, ExportingCompany
from shrimp_panel.models import ShrimpProduct

def qr_code_path(instance, filename):
    return os.path.join("qrcodes", f"{instance.batch_number}_{filename}")

class ProductPackage(models.Model):
    shrimp_product = models.ForeignKey(ShrimpProduct, on_delete=models.CASCADE, related_name="packages")
    farming_company = models.ForeignKey(ShrimpFarmingCompany, on_delete=models.CASCADE, verbose_name="شرکت پرورش‌دهنده")
    exporting_company = models.ForeignKey(ExportingCompany, on_delete=models.CASCADE, verbose_name="شرکت صادرکننده")
    package_weight = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="وزن هر بسته (کیلوگرم)")
    quantity = models.PositiveIntegerField(default=1, verbose_name="تعداد بسته‌ها")  # فیلد جدید برای تعداد
    production_date = models.DateField(verbose_name="تاریخ تولید", default=timezone.now)
    expiration_date = models.DateField(verbose_name="تاریخ انقضا", default=timezone.now() + timezone.timedelta(days=365))
    batch_number = models.CharField(max_length=100, verbose_name="شماره بچ", unique=True)
    qr_code = models.ImageField(upload_to=qr_code_path, blank=True, verbose_name="QR Code")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "بسته محصول"
        verbose_name_plural = "بسته‌های محصول"

    def save(self, *args, **kwargs):
        if not self.batch_number:
            self.batch_number = f"BATCH-{uuid.uuid4().hex[:10].upper()}"
        
        if not self.production_date:
            self.production_date = timezone.now().date()
        
        if not self.expiration_date:
            self.expiration_date = self.production_date + timezone.timedelta(days=365)
        
        super().save(*args, **kwargs)
        
        if not self.qr_code:
            self.generate_qr_code()
    
    def generate_qr_code(self):
        # محاسبه وزن کل
        total_weight = self.package_weight * self.quantity
        
        qr_data = f"""
        اطلاعات بسته محصول:
        شماره بچ: {self.batch_number}
        محصول: {self.shrimp_product.product_name}
        نوع میگو: {self.shrimp_product.shrimp_type}
        شرکت پرورش‌دهنده: {self.farming_company.company_name}
        شرکت صادرکننده: {self.exporting_company.company_name}
        وزن هر بسته: {self.package_weight} کیلوگرم
        تعداد بسته‌ها: {self.quantity}
        وزن کل: {total_weight} کیلوگرم
        تاریخ تولید: {self.production_date}
        تاریخ انقضا: {self.expiration_date}
        کد پشتیبانی: {self.shrimp_product.support_code}
        """
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(qr_data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        filename = f"qr_code_{self.batch_number}.png"
        self.qr_code.save(filename, ContentFile(buffer.getvalue()), save=False)
        
        super().save()

    def __str__(self):
        return f"{self.batch_number} - {self.shrimp_product.product_name} (تعداد: {self.quantity})"
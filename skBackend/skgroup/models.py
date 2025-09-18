from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class SubmitForm(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    full_name=models.CharField(max_length=100)
    city=models.CharField(max_length=50)
    state=models.CharField(max_length=100)
    mobile_no=models.CharField(max_length=15)
    whatsApp_no=models.CharField(max_length=15)
    Bank_account_no=models.CharField(max_length=20)
    adhar_no=models.CharField(max_length=12)
    pan_no=models.CharField(max_length=30)
    investment=models.IntegerField()
    Investment_accpected=models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.full_name} - {self.investment} - {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"

    
class SKGroupSummary(models.Model):
    total_investments = models.DecimalField(max_digits=15, decimal_places=2)
    total_returns = models.DecimalField(max_digits=15, decimal_places=2)
    total_profits = models.DecimalField(max_digits=15, decimal_places=2)
    current_running = models.DecimalField(max_digits=15, decimal_places=2)
    available_investment = models.DecimalField(max_digits=15, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SK Summary ({self.created_at.strftime('%Y-%m-%d')})"
    
class InvestmentDetail(models.Model):
    invested_in = models.CharField(max_length=100)   # Example: Real Estate, Stocks
    investment = models.DecimalField(max_digits=12, decimal_places=2)
    invested_date = models.DateField()
    returns = models.DecimalField(max_digits=12, decimal_places=2)
    profits = models.DecimalField(max_digits=12, decimal_places=2)
    returns_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.invested_in} - {self.investment}"

class EnquiryForm(models.Model):
    name=models.CharField(max_length=70)
    mobile=models.CharField(max_length=15)
    altMobile=models.CharField(max_length=15)
    Requirement=models.CharField(max_length=350)
    

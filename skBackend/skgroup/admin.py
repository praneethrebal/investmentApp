from sre_constants import IN
from django.contrib import admin
from .models import SubmitForm,EnquiryForm,InvestmentDetail,SKGroupSummary

# Register your models here.

admin.site.register(SubmitForm)
admin.site.register(EnquiryForm)
admin.site.register(InvestmentDetail)
admin.site.register(SKGroupSummary)

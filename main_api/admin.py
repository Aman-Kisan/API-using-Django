from django.contrib import admin
from .models import Company,Employee
# Register your models here.

class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name','location','c_type')
    search_fields = ('name',)

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name','email','company__name')
    list_filter = ('company__name',)

admin.site.register(Company,CompanyAdmin)
admin.site.register(Employee,EmployeeAdmin)

''' to create user

    python manage.py createsuperuser
    user: "amank"
    email: "amank@gmail.com"
    pass: "amank"

 '''
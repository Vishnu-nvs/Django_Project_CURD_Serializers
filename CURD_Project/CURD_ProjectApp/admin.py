from django.contrib import admin
from .models import Employee
# Register your models here.
class Employeeadmin(admin.ModelAdmin):
    list_display=["Emp_id","Emp_name","Emp_date_join","Emp_Position","Emp_salary"]
admin.site.register(Employee,Employeeadmin)
    

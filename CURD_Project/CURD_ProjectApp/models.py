from django.db import models

# Create your models here.
class Employee(models.Model):
    Emp_id=models.AutoField(primary_key=True)
    Emp_name=models.CharField(max_length=100)
    Emp_date_join=models.DateField()
    choices=[('Manager','Manager'),('Developer','Developer'),('Tester','Tester')]
    Emp_Position=models.CharField(choices=choices,max_length=20)
    Emp_salary=models.FloatField()

    def __str__(self):
        return self.Emp_name

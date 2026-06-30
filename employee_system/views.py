from django.shortcuts import render
from employee_system.models import Employee

def fetchData(request):
    employee = Employee.objects.all()
    print(employee)
    return render(request,"employee_system/index.html",{"a":employee})

from django.shortcuts import render
from .serializers import EmployeeSerializer
from .models import Employee
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(['POST'])
def employee_create(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)


@api_view(['GET'])
def employee_dataview(request):
    employees = Employee.objects.all()
    serializer = EmployeeSerializer(employees,many=True)
    return Response(serializer.data,status=200)


@api_view(['PUT'])
def employee_Update(request):
    emp_id = request.data.get('Emp_id')
    if not emp_id:
        return Response({"error": "Emp_id is required"}, status=400)
    try:
        employee = Employee.objects.get(Emp_id=emp_id)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)
    serializer = EmployeeSerializer(employee, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def employee_Delete(request, emp_id):
    try:
        employee = Employee.objects.get(Emp_id=emp_id)
    except Employee.DoesNotExist:
        return Response({"error": "Employee not found"}, status=404)
    employee.delete()
    return Response({"message": "Employee deleted successfully"}, status=200)
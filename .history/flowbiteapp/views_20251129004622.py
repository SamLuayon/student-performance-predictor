# flowbiteapp/views.py
from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard.html')

# Add this new function
def student_list(request):
    return render(request, 'student_list.html')

def add_student(request):
    return render(request, 'add_student.html')

def edit_student(request):
    return render(request, 'edit_student.html')

def prediction_input(request):
    return render(request, 'prediction_input.html')

def prediction_result(request):
    return render(request, 'prediction_result.html')

def prediction_result(request):
    return render(request, 'prediction_result.html')
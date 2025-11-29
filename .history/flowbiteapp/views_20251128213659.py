# flowbiteapp/views.py
from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard.html')

# Add this new function
def student_list(request):
    return render(request, 'student_list.html')

def add_student(request):
    return render(request, 'add_student.html')
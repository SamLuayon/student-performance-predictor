from django.shortcuts import render

def login_view(request):
    return render(request, 'login.html')

def dashboard(request):
    return render(request, 'dashboard.html')

def settings(request):
    return render(request, 'settings.html')

def student_list(request):
    return render(request, 'student_list.html')

def student_profile(request):
    return render(request, 'student_profile.html')

def add_student(request):
    return render(request, 'add_student.html')

def edit_student(request):
    return render(request, 'edit_student.html')

def prediction_input(request):
    return render(request, 'prediction_input.html')

def prediction_result(request):
    return render(request, 'prediction_result.html')

def analytics(request):
    return render(request, 'analytics.html')

def model_management(request):
    return render(request, 'model_management.html')
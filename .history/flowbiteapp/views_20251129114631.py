from django.shortcuts import render

def get_template_path(request, base_name):
    """Determines the correct template directory based on the URL name."""
    current_url_name = request.resolver_match.url_name

    if current_url_name and current_url_name.startswith('teacher_'):
        directory = 'teacher'
    else:
        directory = 'admin' 
        
    return f'{directory}/{base_name}.html'

def login_view(request):
    return render(request, 'login.html')

def dashboard(request):
    if request.resolver_match.url_name == 'dashboard':
        template_path = 'admin/dashboard.html' # Default dashboard route for Admin
    elif request.resolver_match.url_name == 'teacher_dashboard':
        template_path = 'teacher/dashboard.html'
    else:
        template_path = 'admin/dashboard.html' # Default/Fallback

    return render(request, template_path)


def settings(request):
    # Note: Teacher settings is named 'teacher_settings' in urls.py
    return render(request, get_template_path(request, 'settings'))

def student_list(request):
    return render(request, get_template_path(request, 'student_list'))

def student_profile(request):
    return render(request, get_template_path(request, 'student_profile'))

def add_student(request):
    return render(request, get_template_path(request, 'add_student'))

def edit_student(request):
    return render(request, get_template_path(request, 'edit_student'))

def prediction_input(request):
    return render(request, get_template_path(request, 'prediction_input'))

def prediction_result(request):
    return render(request, get_template_path(request, 'prediction_result'))

def analytics(request):
    return render(request, get_template_path(request, 'analytics'))

def model_management(request):
    # Model Management is Admin-only, so the URL name will never be 'teacher_model_management'
    return render(request, 'admin/model_management.html')
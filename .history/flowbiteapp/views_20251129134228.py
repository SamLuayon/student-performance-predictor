from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from functools import wraps


def role_required(view_func):
    """Decorator that enforces login and redirects users to the correct
    namespace based on their role (staff -> /admin/, non-staff -> /teacher/).
    It also prevents users from accessing the other role's routes by
    redirecting them to the equivalent path for their role.
    """
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        # If not authenticated, send to login
        if not request.user.is_authenticated:
            return redirect('login')

        path = request.path
        # Teacher user (non-staff) trying to access `/admin/` routes -> send to `/teacher/`
        if path.startswith('/admin/') and not request.user.is_staff:
            new_path = path.replace('/admin/', '/teacher/', 1)
            return redirect(new_path)

        # Staff user trying to access `/teacher/` routes -> send to `/admin/`
        if path.startswith('/teacher/') and request.user.is_staff:
            new_path = path.replace('/teacher/', '/admin/', 1)
            return redirect(new_path)

        return view_func(request, *args, **kwargs)

    return _wrapped

def get_template_path(request, base_name):
    """Determines the correct template directory based on the URL name."""
    current_url_name = request.resolver_match.url_name

    if current_url_name and current_url_name.startswith('teacher_'):
        directory = 'teacher'
    else:
        directory = 'admin'

    return f'{directory}/{base_name}.html'

def login_view(request):
    # Handle POST login form
    if request.method == 'POST':
        # Accept either `username` or `email` field from the form
        username = request.POST.get('username') or request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect based on role
            if user.is_staff:
                return redirect('dashboard')
            else:
                return redirect('teacher_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')

@role_required
def dashboard(request):
    if request.resolver_match.url_name == 'teacher_dashboard':
        template_path = 'teacher/dashboard.html'
    else:
        template_path = 'admin/dashboard.html'  # This covers 'dashboard' for Admin
    return render(request, template_path)


@role_required
def settings(request):
    return render(request, get_template_path(request, 'settings'))

@role_required
def student_list(request):
    return render(request, get_template_path(request, 'student_list'))

@role_required
def student_profile(request):
    return render(request, get_template_path(request, 'student_profile'))

@role_required
def add_student(request):
    return render(request, get_template_path(request, 'add_student'))

@role_required
def edit_student(request):
    return render(request, get_template_path(request, 'edit_student'))

@role_required
def prediction_input(request):
    return render(request, get_template_path(request, 'prediction_input'))

@role_required
def prediction_result(request):
    return render(request, get_template_path(request, 'prediction_result'))

@role_required
def analytics(request):
    return render(request, get_template_path(request, 'analytics'))

@role_required
def model_management(request):
    return render(request, 'admin/model_management.html')
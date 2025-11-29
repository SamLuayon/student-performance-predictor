"""
URL configuration for flowbiteapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# flowbiteapp/urls.py
"""
URL configuration for flowbiteapp project.
"""
from django.contrib import admin
from django.urls import path
from . import views

# NOTE: The root path ('') in the main project URLConf usually directs to a view 
# that handles role-based routing (e.g., check if user is admin or teacher).

urlpatterns = [
    # ---------------------------
    # 1. BASE SYSTEM & AUTH
    # ---------------------------
    path('admin/', admin.site.urls),
    path('login/', views.login_view, name='login'),
    # This view will check the user's role and render the appropriate dashboard template.
    path('', views.dashboard, name='dashboard'), 

    # ---------------------------
    # 2. ADMIN USER URLS (FULL ACCESS)
    # ---------------------------
    path('admin/settings/', views.settings, name='settings'),
    path('admin/models/', views.model_management, name='model_management'),

    # Student Management (All CRUD operations should point to Admin templates)
    path('admin/students/', views.student_list, name='student_list'),
    path('admin/students/add/', views.add_student, name='add_student'),
    path('admin/students/edit/', views.edit_student, name='edit_student'),
    path('admin/students/profile/', views.student_profile, name='student_profile'),
    
    # Prediction/Analytics (Full data access)
    path('admin/predict/', views.prediction_input, name='prediction_input'),
    path('admin/predict/result/', views.prediction_result, name='prediction_result'),
    path('admin/analytics/', views.analytics, name='analytics'),


    # ---------------------------
    # 3. TEACHER USER URLS (RESTRICTED ACCESS)
    # ---------------------------
    # NOTE: The view functions (e.g., views.student_list) must determine which 
    # template (admin/... or teacher/...) to render based on user permissions.
    path('teacher/students/', views.student_list, name='teacher_student_list'),
    path('teacher/students/add/', views.add_student, name='teacher_add_student'), # Teachers can add students
    path('teacher/students/edit/', views.edit_student, name='teacher_edit_student'), # Teachers can edit students
    path('teacher/students/profile/', views.student_profile, name='teacher_student_profile'),
    
    path('teacher/predict/', views.prediction_input, name='teacher_prediction_input'),
    path('teacher/predict/result/', views.prediction_result, name='teacher_prediction_result'),
    path('teacher/analytics/', views.analytics, name='teacher_analytics'),
    
    path('teacher/settings/', views.settings, name='teacher_settings'), 
]

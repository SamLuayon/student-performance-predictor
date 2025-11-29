from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    # ---------------------------
    # 1. BASE SYSTEM & AUTH
    # ---------------------------
    path('admin/', admin.site.urls),
    # Map the login view to the root URL (/)
    path('', views.login_view, name='login'), 
    
    # Explicit Admin Dashboard Route
    path('admin/dashboard/', views.dashboard, name='dashboard'), 

    # ---------------------------
    # 2. ADMIN USER URLS (FULL ACCESS)
    # ---------------------------
    path('admin/settings/', views.settings, name='settings'),
    path('admin/models/', views.model_management, name='model_management'),

    path('admin/students/', views.student_list, name='student_list'),
    path('admin/students/add/', views.add_student, name='add_student'),
    path('admin/students/edit/', views.edit_student, name='edit_student'),
    path('admin/students/profile/', views.student_profile, name='student_profile'),

    path('admin/predict/', views.prediction_input, name='prediction_input'),
    path('admin/predict/result/', views.prediction_result, name='prediction_result'),
    path('admin/analytics/', views.analytics, name='analytics'),

    # ---------------------------
    # 3. TEACHER USER URLS (RESTRICTED ACCESS)
    # ---------------------------
    path('teacher/dashboard/', views.dashboard, name='teacher_dashboard'),
    
    path('teacher/students/', views.student_list, name='teacher_student_list'),
    path('teacher/students/add/', views.add_student, name='teacher_add_student'), 
    path('teacher/students/edit/', views.edit_student, name='teacher_edit_student'),
    path('teacher/students/profile/', views.student_profile, name='teacher_student_profile'),
    
    path('teacher/predict/', views.prediction_input, name='teacher_prediction_input'),
    path('teacher/predict/result/', views.prediction_result, name='teacher_prediction_result'),
    path('teacher/analytics/', views.analytics, name='teacher_analytics'),
    
    path('teacher/settings/', views.settings, name='teacher_settings'), 
]
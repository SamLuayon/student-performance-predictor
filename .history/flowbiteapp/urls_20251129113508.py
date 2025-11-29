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
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login_view, name='login'),
    path('', views.dashboard, name='dashboard'),
    path('admin/settings/', views.settings, name='settings'),
    path('admin/students/', views.student_list, name='student_list'),
    path('admin/students/add/', views.add_student, name='add_student'),
    path('admin/students/edit/', views.edit_student, name='edit_student'),
    path('admin/students/profile/', views.student_profile, name='student_profile'),
    path('admin/predict/', views.prediction_input, name='prediction_input'),
    path('admin/predict/result/', views.prediction_result, name='prediction_result'),
    path('admin/analytics/', views.analytics, name='analytics'),
    path('admin/models/', views.model_management, name='model_management'),

]

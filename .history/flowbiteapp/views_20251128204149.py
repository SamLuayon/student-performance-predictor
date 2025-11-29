from django.shortcuts import render

def dashboard(request):
    # This points to templates/dashboard.html
    return render(request, 'dashboard.html')


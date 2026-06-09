from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Section

# Create your views here.

def landing_page(request):
    sections = Section.objects.all()[:6]
    return render(request, 'landing/landing.html', {'sections': sections})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

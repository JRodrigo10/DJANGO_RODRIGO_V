from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('panel/', views.dashboard, name='dashboard'),
]
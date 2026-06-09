
from django.urls import path
from .views import home_view,validar_view
urlpatterns = [
    path('inicio/', home_view, name='home'),
    path('validar/', validar_view, name='login'),
]
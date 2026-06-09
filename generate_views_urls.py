import os

models = [
    'Categoria', 'Marca', 'Proveedor', 'Descuento', 'Producto', 
    'Carrito', 'DetalleCarrito', 'Pedido', 'DetallePedido', 'Pago', 'detalle_pago'
]

views_path = 'backend/views.py'
urls_path = 'backend/urls.py'

# Read existing views.py to see what's there
with open(views_path, 'r', encoding='utf-8') as f:
    views_content = f.read()

# Add imports if missing
if 'from .models import' in views_content:
    # Let's just recreate the entire views.py to be clean
    pass

new_views_content = """from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import persona, Categoria, Marca, Proveedor, Descuento, Producto, Carrito, DetalleCarrito, Pedido, DetallePedido, Pago, detalle_pago

@login_required
def dashboard_home(request):
    return render(request, 'backend/dashboard_home.html')

class PersonaListView(LoginRequiredMixin, ListView):
    model = persona
    template_name = 'backend/persona_list.html'
    context_object_name = 'personas'

class PersonaCreateView(LoginRequiredMixin, CreateView):
    model = persona
    template_name = 'backend/persona_form.html'
    fields = ['usuario', 'dni', 'telefono', 'direccion']
    success_url = reverse_lazy('backend:persona_list')

class PersonaUpdateView(LoginRequiredMixin, UpdateView):
    model = persona
    template_name = 'backend/persona_form.html'
    fields = ['usuario', 'dni', 'telefono', 'direccion']
    success_url = reverse_lazy('backend:persona_list')

class PersonaDeleteView(LoginRequiredMixin, DeleteView):
    model = persona
    template_name = 'backend/persona_confirm_delete.html'
    success_url = reverse_lazy('backend:persona_list')

"""

view_template = """class {model}ListView(LoginRequiredMixin, ListView):
    model = {model}
    template_name = 'backend/{model_lower}_list.html'

class {model}CreateView(LoginRequiredMixin, CreateView):
    model = {model}
    template_name = 'backend/{model_lower}_form.html'
    fields = '__all__'
    success_url = reverse_lazy('backend:{model_lower}_list')

class {model}UpdateView(LoginRequiredMixin, UpdateView):
    model = {model}
    template_name = 'backend/{model_lower}_form.html'
    fields = '__all__'
    success_url = reverse_lazy('backend:{model_lower}_list')

class {model}DeleteView(LoginRequiredMixin, DeleteView):
    model = {model}
    template_name = 'backend/{model_lower}_confirm_delete.html'
    success_url = reverse_lazy('backend:{model_lower}_list')

"""

for model in models:
    new_views_content += view_template.format(model=model, model_lower=model.lower())

with open(views_path, 'w', encoding='utf-8') as f:
    f.write(new_views_content)


new_urls_content = """from django.urls import path
from . import views

app_name = 'backend'

urlpatterns = [
    path('dashboard/', views.dashboard_home, name='dashboard_home'),
    
    path('personas/', views.PersonaListView.as_view(), name='persona_list'),
    path('personas/crear/', views.PersonaCreateView.as_view(), name='persona_create'),
    path('personas/<uuid:pk>/editar/', views.PersonaUpdateView.as_view(), name='persona_update'),
    path('personas/<uuid:pk>/eliminar/', views.PersonaDeleteView.as_view(), name='persona_delete'),
"""

url_template = """
    path('{model_lower}s/', views.{model}ListView.as_view(), name='{model_lower}_list'),
    path('{model_lower}s/crear/', views.{model}CreateView.as_view(), name='{model_lower}_create'),
    path('{model_lower}s/<uuid:pk>/editar/', views.{model}UpdateView.as_view(), name='{model_lower}_update'),
    path('{model_lower}s/<uuid:pk>/eliminar/', views.{model}DeleteView.as_view(), name='{model_lower}_delete'),
"""

for model in models:
    new_urls_content += url_template.format(model=model, model_lower=model.lower())

new_urls_content += "]\n"

with open(urls_path, 'w', encoding='utf-8') as f:
    f.write(new_urls_content)

print("Views and URLs updated!")

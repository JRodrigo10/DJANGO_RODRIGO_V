from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import PersonaForm
from .models import persona, Categoria, Marca, Proveedor, Descuento, Producto, Carrito, DetalleCarrito, Pedido, DetallePedido, Pago, detalle_pago

@login_required
def dashboard_home(request):
    return render(request, 'backend/dashboard_home.html')

def custom_logout(request):
    logout(request)
    return redirect('home')

class PersonaListView(LoginRequiredMixin, ListView):
    model = persona
    template_name = 'backend/persona_list.html'
    context_object_name = 'personas'

class PersonaCreateView(LoginRequiredMixin, CreateView):
    model = persona
    form_class = PersonaForm
    template_name = 'backend/persona_form.html'
    success_url = reverse_lazy('backend:persona_list')


class PersonaUpdateView(LoginRequiredMixin, UpdateView):
    model = persona
    form_class = PersonaForm
    template_name = 'backend/persona_form.html'
    success_url = reverse_lazy('backend:persona_list')

class PersonaDeleteView(LoginRequiredMixin, DeleteView):
    model = persona
    template_name = 'backend/persona_confirm_delete.html'
    success_url = reverse_lazy('backend:persona_list')

class CategoriaListView(LoginRequiredMixin, ListView):
    model = Categoria
    template_name = 'backend/categoria_list.html'

class CategoriaCreateView(LoginRequiredMixin, CreateView):
    model = Categoria
    template_name = 'backend/categoria_form.html'
    fields = ['nombre', 'descripcion', 'estado', 'imagen', 'fecha_creacion']
    success_url = reverse_lazy('backend:categoria_list')

class CategoriaUpdateView(LoginRequiredMixin, UpdateView):
    model = Categoria
    template_name = 'backend/categoria_form.html'
    fields = ['nombre', 'descripcion', 'estado', 'imagen', 'fecha_creacion']
    success_url = reverse_lazy('backend:categoria_list')

class CategoriaDeleteView(LoginRequiredMixin, DeleteView):
    model = Categoria
    template_name = 'backend/categoria_confirm_delete.html'
    success_url = reverse_lazy('backend:categoria_list')

class MarcaListView(LoginRequiredMixin, ListView):
    model = Marca
    template_name = 'backend/marca_list.html'

class MarcaCreateView(LoginRequiredMixin, CreateView):
    model = Marca
    template_name = 'backend/marca_form.html'
    fields = ['nombre', 'marca', 'estado', 'pais_origen', 'fecha_fundacion', 'sitio_web', 'destacados']
    success_url = reverse_lazy('backend:marca_list')

class MarcaUpdateView(LoginRequiredMixin, UpdateView):
    model = Marca
    template_name = 'backend/marca_form.html'
    fields = ['nombre', 'marca', 'estado', 'pais_origen', 'fecha_fundacion', 'sitio_web', 'destacados']
    success_url = reverse_lazy('backend:marca_list')

class MarcaDeleteView(LoginRequiredMixin, DeleteView):
    model = Marca
    template_name = 'backend/marca_confirm_delete.html'
    success_url = reverse_lazy('backend:marca_list')

class ProveedorListView(LoginRequiredMixin, ListView):
    model = Proveedor
    template_name = 'backend/proveedor_list.html'

class ProveedorCreateView(LoginRequiredMixin, CreateView):
    model = Proveedor
    template_name = 'backend/proveedor_form.html'
    fields = ['id_persona', 'ruc', 'telefono_empresa', 'direccion_empresa', 'fecha_registro', 'estado']
    success_url = reverse_lazy('backend:proveedor_list')

class ProveedorUpdateView(LoginRequiredMixin, UpdateView):
    model = Proveedor
    template_name = 'backend/proveedor_form.html'
    fields = ['id_persona', 'ruc', 'telefono_empresa', 'direccion_empresa', 'fecha_registro', 'estado']
    success_url = reverse_lazy('backend:proveedor_list')

class ProveedorDeleteView(LoginRequiredMixin, DeleteView):
    model = Proveedor
    template_name = 'backend/proveedor_confirm_delete.html'
    success_url = reverse_lazy('backend:proveedor_list')

class DescuentoListView(LoginRequiredMixin, ListView):
    model = Descuento
    template_name = 'backend/descuento_list.html'

class DescuentoCreateView(LoginRequiredMixin, CreateView):
    model = Descuento
    template_name = 'backend/descuento_form.html'
    fields = ['nombre', 'descripcion', 'porcentaje', 'fecha_inicio', 'fecha_fin', 'limite_uso', 'estado']
    success_url = reverse_lazy('backend:descuento_list')

class DescuentoUpdateView(LoginRequiredMixin, UpdateView):
    model = Descuento
    template_name = 'backend/descuento_form.html'
    fields = ['nombre', 'descripcion', 'porcentaje', 'fecha_inicio', 'fecha_fin', 'limite_uso', 'estado']
    success_url = reverse_lazy('backend:descuento_list')

class DescuentoDeleteView(LoginRequiredMixin, DeleteView):
    model = Descuento
    template_name = 'backend/descuento_confirm_delete.html'
    success_url = reverse_lazy('backend:descuento_list')

class ProductoListView(LoginRequiredMixin, ListView):
    model = Producto
    template_name = 'backend/producto_list.html'

class ProductoCreateView(LoginRequiredMixin, CreateView):
    model = Producto
    template_name = 'backend/producto_form.html'
    fields = [
        'nombre', 'descripcion', 'precio', 'stock', 'imagen', 'estado',
        'categoria', 'marca', 'proveedor', 'descuento',
    ]
    success_url = reverse_lazy('backend:producto_list')

class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    template_name = 'backend/producto_form.html'
    fields = [
        'nombre', 'descripcion', 'precio', 'stock', 'imagen', 'estado',
        'categoria', 'marca', 'proveedor', 'descuento',
    ]
    success_url = reverse_lazy('backend:producto_list')

class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'backend/producto_confirm_delete.html'
    success_url = reverse_lazy('backend:producto_list')

class CarritoListView(LoginRequiredMixin, ListView):
    model = Carrito
    template_name = 'backend/carrito_list.html'

class CarritoCreateView(LoginRequiredMixin, CreateView):
    model = Carrito
    template_name = 'backend/carrito_form.html'
    fields = ['persona', 'creado', 'estado', 'total', 'activo']
    success_url = reverse_lazy('backend:carrito_list')

class CarritoUpdateView(LoginRequiredMixin, UpdateView):
    model = Carrito
    template_name = 'backend/carrito_form.html'
    fields = ['persona', 'creado', 'estado', 'total', 'activo']
    success_url = reverse_lazy('backend:carrito_list')

class CarritoDeleteView(LoginRequiredMixin, DeleteView):
    model = Carrito
    template_name = 'backend/carrito_confirm_delete.html'
    success_url = reverse_lazy('backend:carrito_list')

class DetalleCarritoListView(LoginRequiredMixin, ListView):
    model = DetalleCarrito
    template_name = 'backend/detallecarrito_list.html'

class DetalleCarritoCreateView(LoginRequiredMixin, CreateView):
    model = DetalleCarrito
    template_name = 'backend/detallecarrito_form.html'
    fields = ['carrito', 'producto', 'cantidad', 'precio_unitario', 'subtotal', 'fecha_agregado']
    success_url = reverse_lazy('backend:detallecarrito_list')

class DetalleCarritoUpdateView(LoginRequiredMixin, UpdateView):
    model = DetalleCarrito
    template_name = 'backend/detallecarrito_form.html'
    fields = ['carrito', 'producto', 'cantidad', 'precio_unitario', 'subtotal', 'fecha_agregado']
    success_url = reverse_lazy('backend:detallecarrito_list')

class DetalleCarritoDeleteView(LoginRequiredMixin, DeleteView):
    model = DetalleCarrito
    template_name = 'backend/detallecarrito_confirm_delete.html'
    success_url = reverse_lazy('backend:detallecarrito_list')

class PedidoListView(LoginRequiredMixin, ListView):
    model = Pedido
    template_name = 'backend/pedido_list.html'

class PedidoCreateView(LoginRequiredMixin, CreateView):
    model = Pedido
    template_name = 'backend/pedido_form.html'
    fields = [
        'persona', 'direccion_envio', 'telefono_contacto', 'metodo_envio',
        'fecha', 'total', 'estado', 'observaciones', 'codigo_pedido',
    ]
    success_url = reverse_lazy('backend:pedido_list')

class PedidoUpdateView(LoginRequiredMixin, UpdateView):
    model = Pedido
    template_name = 'backend/pedido_form.html'
    fields = [
        'persona', 'direccion_envio', 'telefono_contacto', 'metodo_envio',
        'fecha', 'total', 'estado', 'observaciones', 'codigo_pedido',
    ]
    success_url = reverse_lazy('backend:pedido_list')

class PedidoDeleteView(LoginRequiredMixin, DeleteView):
    model = Pedido
    template_name = 'backend/pedido_confirm_delete.html'
    success_url = reverse_lazy('backend:pedido_list')

class DetallePedidoListView(LoginRequiredMixin, ListView):
    model = DetallePedido
    template_name = 'backend/detallepedido_list.html'

class DetallePedidoCreateView(LoginRequiredMixin, CreateView):
    model = DetallePedido
    template_name = 'backend/detallepedido_form.html'
    fields = ['pedido', 'producto', 'cantidad', 'subtotal', 'descuento', 'precio']
    success_url = reverse_lazy('backend:detallepedido_list')

class DetallePedidoUpdateView(LoginRequiredMixin, UpdateView):
    model = DetallePedido
    template_name = 'backend/detallepedido_form.html'
    fields = ['pedido', 'producto', 'cantidad', 'subtotal', 'descuento', 'precio']
    success_url = reverse_lazy('backend:detallepedido_list')

class DetallePedidoDeleteView(LoginRequiredMixin, DeleteView):
    model = DetallePedido
    template_name = 'backend/detallepedido_confirm_delete.html'
    success_url = reverse_lazy('backend:detallepedido_list')

class PagoListView(LoginRequiredMixin, ListView):
    model = Pago
    template_name = 'backend/pago_list.html'

class PagoCreateView(LoginRequiredMixin, CreateView):
    model = Pago
    template_name = 'backend/pago_form.html'
    fields = ['pedido', 'estado', 'transaccion_id', 'monto', 'metodo', 'fecha']
    success_url = reverse_lazy('backend:pago_list')

class PagoUpdateView(LoginRequiredMixin, UpdateView):
    model = Pago
    template_name = 'backend/pago_form.html'
    fields = ['pedido', 'estado', 'transaccion_id', 'monto', 'metodo', 'fecha']
    success_url = reverse_lazy('backend:pago_list')

class PagoDeleteView(LoginRequiredMixin, DeleteView):
    model = Pago
    template_name = 'backend/pago_confirm_delete.html'
    success_url = reverse_lazy('backend:pago_list')

class detalle_pagoListView(LoginRequiredMixin, ListView):
    model = detalle_pago
    template_name = 'backend/detalle_pago_list.html'

class detalle_pagoCreateView(LoginRequiredMixin, CreateView):
    model = detalle_pago
    template_name = 'backend/detalle_pago_form.html'
    fields = ['pago', 'producto', 'cantidad', 'subtotal', 'descuento', 'precio', 'total', 'estado']
    success_url = reverse_lazy('backend:detalle_pago_list')

class detalle_pagoUpdateView(LoginRequiredMixin, UpdateView):
    model = detalle_pago
    template_name = 'backend/detalle_pago_form.html'
    fields = ['pago', 'producto', 'cantidad', 'subtotal', 'descuento', 'precio', 'total', 'estado']
    success_url = reverse_lazy('backend:detalle_pago_list')

class detalle_pagoDeleteView(LoginRequiredMixin, DeleteView):
    model = detalle_pago
    template_name = 'backend/detalle_pago_confirm_delete.html'
    success_url = reverse_lazy('backend:detalle_pago_list')


@login_required
def configuracion_view(request):
    stats = {
        'personas': persona.objects.count(),
        'categorias': Categoria.objects.count(),
        'marcas': Marca.objects.count(),
        'proveedores': Proveedor.objects.count(),
        'descuentos': Descuento.objects.count(),
        'productos': Producto.objects.count(),
        'carritos': Carrito.objects.count(),
        'detalle_carritos': DetalleCarrito.objects.count(),
        'pedidos': Pedido.objects.count(),
        'detalle_pedidos': DetallePedido.objects.count(),
        'pagos': Pago.objects.count(),
        'detalle_pagos': detalle_pago.objects.count(),
    }
    
    success_msg = None
    if request.method == 'POST':
        success_msg = "Configuraciones actualizadas exitosamente."
        
    return render(request, 'backend/configuracion.html', {
        'stats': stats,
        'success_msg': success_msg,
    })


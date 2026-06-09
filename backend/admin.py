from django.contrib import admin

from .models import (
    persona,
    Categoria,
    Marca,
    Proveedor,
    Descuento,
    Producto,
    Carrito,
    DetalleCarrito,
    Pedido,
    DetallePedido,
    Pago,
    detalle_pago,
)


@admin.register(persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'dni', 'telefono', 'direccion')
    search_fields = ('dni', 'usuario__username', 'usuario__first_name', 'usuario__last_name')


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'estado', 'fecha_creacion')
    search_fields = ('nombre',)


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'estado', 'pais_origen', 'destacados')
    search_fields = ('nombre',)


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('ruc', 'id_persona', 'telefono_empresa', 'estado')
    search_fields = ('ruc',)


@admin.register(Descuento)
class DescuentoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'porcentaje', 'fecha_inicio', 'fecha_fin', 'estado')


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'categoria', 'marca', 'estado')
    search_fields = ('nombre',)


@admin.register(Carrito)
class CarritoAdmin(admin.ModelAdmin):
    list_display = ('persona', 'estado', 'total', 'activo', 'creado')


@admin.register(DetalleCarrito)
class DetalleCarritoAdmin(admin.ModelAdmin):
    list_display = ('carrito', 'producto', 'cantidad', 'subtotal')


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('codigo_pedido', 'persona', 'total', 'estado', 'fecha')
    search_fields = ('codigo_pedido',)


@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'producto', 'cantidad', 'precio', 'subtotal')


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('pk', 'pedido', 'monto', 'metodo', 'estado', 'fecha')


@admin.register(detalle_pago)
class DetallePagoAdmin(admin.ModelAdmin):
    list_display = ('pago', 'producto', 'cantidad', 'total', 'estado')

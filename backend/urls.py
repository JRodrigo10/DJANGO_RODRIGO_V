from django.urls import path
from . import views

app_name = 'backend'

urlpatterns = [
    path('dashboard/', views.dashboard_home, name='dashboard_home'),
    
    path('personas/', views.PersonaListView.as_view(), name='persona_list'),
    path('personas/crear/', views.PersonaCreateView.as_view(), name='persona_create'),
    path('personas/<uuid:pk>/editar/', views.PersonaUpdateView.as_view(), name='persona_update'),
    path('personas/<uuid:pk>/eliminar/', views.PersonaDeleteView.as_view(), name='persona_delete'),

    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categorias/crear/', views.CategoriaCreateView.as_view(), name='categoria_create'),
    path('categorias/<uuid:pk>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categorias/<uuid:pk>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),

    path('marcas/', views.MarcaListView.as_view(), name='marca_list'),
    path('marcas/crear/', views.MarcaCreateView.as_view(), name='marca_create'),
    path('marcas/<uuid:pk>/editar/', views.MarcaUpdateView.as_view(), name='marca_update'),
    path('marcas/<uuid:pk>/eliminar/', views.MarcaDeleteView.as_view(), name='marca_delete'),

    path('proveedors/', views.ProveedorListView.as_view(), name='proveedor_list'),
    path('proveedors/crear/', views.ProveedorCreateView.as_view(), name='proveedor_create'),
    path('proveedors/<uuid:pk>/editar/', views.ProveedorUpdateView.as_view(), name='proveedor_update'),
    path('proveedors/<uuid:pk>/eliminar/', views.ProveedorDeleteView.as_view(), name='proveedor_delete'),

    path('descuentos/', views.DescuentoListView.as_view(), name='descuento_list'),
    path('descuentos/crear/', views.DescuentoCreateView.as_view(), name='descuento_create'),
    path('descuentos/<uuid:pk>/editar/', views.DescuentoUpdateView.as_view(), name='descuento_update'),
    path('descuentos/<uuid:pk>/eliminar/', views.DescuentoDeleteView.as_view(), name='descuento_delete'),

    path('productos/', views.ProductoListView.as_view(), name='producto_list'),
    path('productos/crear/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('productos/<uuid:pk>/editar/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('productos/<uuid:pk>/eliminar/', views.ProductoDeleteView.as_view(), name='producto_delete'),

    path('carritos/', views.CarritoListView.as_view(), name='carrito_list'),
    path('carritos/crear/', views.CarritoCreateView.as_view(), name='carrito_create'),
    path('carritos/<uuid:pk>/editar/', views.CarritoUpdateView.as_view(), name='carrito_update'),
    path('carritos/<uuid:pk>/eliminar/', views.CarritoDeleteView.as_view(), name='carrito_delete'),

    path('detallecarritos/', views.DetalleCarritoListView.as_view(), name='detallecarrito_list'),
    path('detallecarritos/crear/', views.DetalleCarritoCreateView.as_view(), name='detallecarrito_create'),
    path('detallecarritos/<uuid:pk>/editar/', views.DetalleCarritoUpdateView.as_view(), name='detallecarrito_update'),
    path('detallecarritos/<uuid:pk>/eliminar/', views.DetalleCarritoDeleteView.as_view(), name='detallecarrito_delete'),

    path('pedidos/', views.PedidoListView.as_view(), name='pedido_list'),
    path('pedidos/crear/', views.PedidoCreateView.as_view(), name='pedido_create'),
    path('pedidos/<uuid:pk>/editar/', views.PedidoUpdateView.as_view(), name='pedido_update'),
    path('pedidos/<uuid:pk>/eliminar/', views.PedidoDeleteView.as_view(), name='pedido_delete'),

    path('detallepedidos/', views.DetallePedidoListView.as_view(), name='detallepedido_list'),
    path('detallepedidos/crear/', views.DetallePedidoCreateView.as_view(), name='detallepedido_create'),
    path('detallepedidos/<int:pk>/editar/', views.DetallePedidoUpdateView.as_view(), name='detallepedido_update'),
    path('detallepedidos/<int:pk>/eliminar/', views.DetallePedidoDeleteView.as_view(), name='detallepedido_delete'),

    path('pagos/', views.PagoListView.as_view(), name='pago_list'),
    path('pagos/crear/', views.PagoCreateView.as_view(), name='pago_create'),
    path('pagos/<int:pk>/editar/', views.PagoUpdateView.as_view(), name='pago_update'),
    path('pagos/<int:pk>/eliminar/', views.PagoDeleteView.as_view(), name='pago_delete'),

    path('detalle_pagos/', views.detalle_pagoListView.as_view(), name='detalle_pago_list'),
    path('detalle_pagos/crear/', views.detalle_pagoCreateView.as_view(), name='detalle_pago_create'),
    path('detalle_pagos/<int:pk>/editar/', views.detalle_pagoUpdateView.as_view(), name='detalle_pago_update'),
    path('detalle_pagos/<int:pk>/eliminar/', views.detalle_pagoDeleteView.as_view(), name='detalle_pago_delete'),
    
    path('configuracion/', views.configuracion_view, name='configuracion'),
]

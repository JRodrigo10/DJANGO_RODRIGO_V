import os

file_path = r'c:\Users\Rodrigo\OneDrive\Documents\GitHub\DJANGO_RODRIGO_IV\DJANGO_PRUEBA\mi_proyecto_django\template\backend\base_dashboard.html'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

replacements = {
    'href="#"><i class="fa-solid fa-tags"></i> Categoria': 'href="{% url \'backend:categoria_list\' %}"><i class="fa-solid fa-tags"></i> Categoria',
    'href="#"><i class="fa-solid fa-star"></i> Marca': 'href="{% url \'backend:marca_list\' %}"><i class="fa-solid fa-star"></i> Marca',
    'href="#"><i class="fa-solid fa-truck"></i> Proveedor': 'href="{% url \'backend:proveedor_list\' %}"><i class="fa-solid fa-truck"></i> Proveedor',
    'href="#"><i class="fa-solid fa-percent"></i> Descuento': 'href="{% url \'backend:descuento_list\' %}"><i class="fa-solid fa-percent"></i> Descuento',
    'href="#"><i class="fa-solid fa-box"></i> Producto': 'href="{% url \'backend:producto_list\' %}"><i class="fa-solid fa-box"></i> Producto',
    'href="#"><i class="fa-solid fa-shopping-cart"></i> Carrito': 'href="{% url \'backend:carrito_list\' %}"><i class="fa-solid fa-shopping-cart"></i> Carrito',
    'href="#"><i class="fa-solid fa-list-check"></i> DetalleCarrito': 'href="{% url \'backend:detallecarrito_list\' %}"><i class="fa-solid fa-list-check"></i> DetalleCarrito',
    'href="#"><i class="fa-solid fa-clipboard-list"></i> Pedido': 'href="{% url \'backend:pedido_list\' %}"><i class="fa-solid fa-clipboard-list"></i> Pedido',
    'href="#"><i class="fa-solid fa-file-invoice"></i> DetallePedido': 'href="{% url \'backend:detallepedido_list\' %}"><i class="fa-solid fa-file-invoice"></i> DetallePedido',
    'href="#"><i class="fa-solid fa-credit-card"></i> Pago': 'href="{% url \'backend:pago_list\' %}"><i class="fa-solid fa-credit-card"></i> Pago',
    'href="#"><i class="fa-solid fa-receipt"></i> detalle_pago': 'href="{% url \'backend:detalle_pago_list\' %}"><i class="fa-solid fa-receipt"></i> detalle_pago',
}

for old, new in replacements.items():
    content = content.replace(old, new)

# Now add active class logic
for model in ['categoria', 'marca', 'proveedor', 'descuento', 'producto', 'carrito', 'detallecarrito', 'pedido', 'detallepedido', 'pago', 'detalle_pago']:
    content = content.replace(
        f'<li>\n                <a href="{{% url \'backend:{model}_list\' %}}">',
        f'<li class="{{% if \'{model}\' in request.resolver_match.url_name %}}active{{% endif %}}">\n                <a href="{{% url \'backend:{model}_list\' %}}">'
    )

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("base_dashboard.html updated!")

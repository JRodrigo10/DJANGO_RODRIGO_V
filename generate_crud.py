import os

models = [
    ('persona', 'Personas', ['usuario', 'dni', 'telefono', 'direccion']),
    ('Categoria', 'Categorias', ['nombre', 'descripcion', 'estado', 'fecha_creacion']),
    ('Marca', 'Marcas', ['nombre', 'marca', 'pais_origen', 'estado', 'sitio_web']),
    ('Proveedor', 'Proveedores', ['id_persona', 'ruc', 'telefono_empresa', 'estado']),
    ('Descuento', 'Descuentos', ['nombre', 'porcentaje', 'fecha_inicio', 'fecha_fin', 'estado']),
    ('Producto', 'Productos', ['nombre', 'precio', 'stock', 'categoria', 'marca', 'estado']),
    ('Carrito', 'Carritos', ['persona', 'creado', 'estado', 'total', 'activo']),
    ('DetalleCarrito', 'Detalles Carrito', ['carrito', 'producto', 'cantidad', 'subtotal']),
    ('Pedido', 'Pedidos', ['persona', 'fecha', 'total', 'estado', 'codigo_pedido']),
    ('DetallePedido', 'Detalles Pedido', ['pedido', 'producto', 'cantidad', 'subtotal']),
    ('Pago', 'Pagos', ['pedido', 'transaccion_id', 'monto', 'metodo', 'estado']),
    ('detalle_pago', 'Detalles Pago', ['pago', 'producto', 'cantidad', 'total', 'estado']),
]

template_dir = 'template/backend/'
os.makedirs(template_dir, exist_ok=True)

# Generate list template
list_template = """{{% extends 'backend/base_dashboard.html' %}}

{{% block title %}}Lista de {verbose_name}{{% endblock %}}

{{% block breadcrumb %}}
<li class="breadcrumb-item active" aria-current="page">{model_name}</li>
{{% endblock %}}

{{% block content %}}
<div class="d-flex justify-content-between align-items-center mb-3">
    <div>
        <a href="{{% url 'backend:{model_lower}_create' %}}" class="btn btn-primary btn-sm rounded-0">
            <i class="fa-solid fa-plus-circle"></i> ADD NEW
        </a>
        <button class="btn btn-light btn-sm border rounded-0 ms-2">
            <i class="fa-solid fa-upload"></i> EXPORT <i class="fa-solid fa-chevron-right ms-1"></i>
        </button>
    </div>
    
    <div class="d-flex align-items-center">
        <div class="input-group input-group-sm w-auto me-3">
            <button class="btn btn-light border rounded-0" type="button"><i class="fa-solid fa-chevron-right"></i></button>
            <input type="text" class="form-control rounded-0" placeholder="Search">
            <button class="btn btn-light border rounded-0" type="button"><i class="fa-solid fa-search"></i></button>
        </div>
        <span class="me-2 text-muted small">Results</span>
        <select class="form-select form-select-sm rounded-0 w-auto">
            <option>10</option>
            <option>20</option>
            <option>50</option>
        </select>
    </div>
</div>

<div class="table-responsive">
    <table class="table table-hover table-bordered mb-0 align-middle">
        <thead class="table-dark">
            <tr>
                <th class="text-center" style="width: 50px;"><i class="fa-solid fa-times"></i></th>
                <th class="text-center" style="width: 150px;">Action</th>
                {headers}
            </tr>
        </thead>
        <tbody>
            {{% for item in object_list %}}
            <tr>
                <td class="text-center"><i class="fa-solid fa-times text-muted"></i></td>
                <td class="text-center action-btns">
                    <div class="btn-group" role="group">
                        <a href="#" class="btn btn-primary text-white border-0 rounded-0" title="Ver" style="background-color: #64b5f6;"><i class="fa-solid fa-eye"></i></a>
                        <a href="{{% url 'backend:{model_lower}_update' item.id %}}" class="btn btn-warning text-dark border-0 rounded-0" title="Editar" style="background-color: #ffca28;"><i class="fa-solid fa-pencil-alt"></i></a>
                        <a href="{{% url 'backend:{model_lower}_delete' item.id %}}" class="btn btn-danger text-white border-0 rounded-0" title="Eliminar" style="background-color: #ef5350;"><i class="fa-solid fa-times-circle"></i></a>
                    </div>
                </td>
                {columns}
            </tr>
            {{% empty %}}
            <tr>
                <td colspan="10" class="text-center py-4">No hay registros.</td>
            </tr>
            {{% endfor %}}
        </tbody>
    </table>
</div>
{{% endblock %}}
"""

# Generate form template
form_template = """{{% extends 'backend/base_dashboard.html' %}}

{{% block title %}}{{% if object %}}Editar {model_name}{{% else %}}Crear {model_name}{{% endif %}}{{% endblock %}}

{{% block breadcrumb %}}
<li class="breadcrumb-item"><a href="{{% url 'backend:{model_lower}_list' %}}">{model_name}</a></li>
<li class="breadcrumb-item active" aria-current="page">{{% if object %}}Editar{{% else %}}Crear{{% endif %}}</li>
{{% endblock %}}

{{% block content %}}
<div class="card rounded-0 shadow-sm border-0">
    <div class="card-header bg-white border-bottom py-3">
        <h5 class="mb-0">{{% if object %}}Editar Registro de {model_name}{{% else %}}Agregar Nuevo {model_name}{{% endif %}}</h5>
    </div>
    <div class="card-body p-4">
        <form method="post" enctype="multipart/form-data">
            {{% csrf_token %}}
            
            {{% if form.non_field_errors %}}
                <div class="alert alert-danger">
                    {{{{ form.non_field_errors }}}}
                </div>
            {{% endif %}}

            <div class="row">
                {{% for field in form %}}
                <div class="col-md-6 mb-3">
                    <label for="{{{{ field.id_for_label }}}}" class="form-label text-muted small fw-bold">{{{{ field.label|upper }}}}</label>
                    {{{{ field }}}}
                    {{% if field.errors %}}
                        <div class="text-danger small mt-1">{{{{ field.errors }}}}</div>
                    {{% endif %}}
                </div>
                {{% endfor %}}
            </div>

            <div class="mt-4 pt-3 border-top text-end">
                <a href="{{% url 'backend:{model_lower}_list' %}}" class="btn btn-light border rounded-0 me-2">Cancelar</a>
                <button type="submit" class="btn btn-primary rounded-0">
                    <i class="fa-solid fa-save"></i> {{% if object %}}Guardar Cambios{{% else %}}Guardar{{% endif %}}
                </button>
            </div>
        </form>
    </div>
</div>

<script>
    document.addEventListener("DOMContentLoaded", function() {{
        var inputs = document.querySelectorAll('input, select, textarea');
        for (var i = 0; i < inputs.length; i++) {{
            if (inputs[i].type !== 'checkbox') {{
                inputs[i].classList.add('form-control');
                inputs[i].classList.add('rounded-0');
            }} else {{
                inputs[i].classList.add('form-check-input');
            }}
        }}
    }});
</script>
{{% endblock %}}
"""

# Generate confirm delete template
delete_template = """{{% extends 'backend/base_dashboard.html' %}}

{{% block title %}}Eliminar {model_name}{{% endblock %}}

{{% block breadcrumb %}}
<li class="breadcrumb-item"><a href="{{% url 'backend:{model_lower}_list' %}}">{model_name}</a></li>
<li class="breadcrumb-item active" aria-current="page">Eliminar</li>
{{% endblock %}}

{{% block content %}}
<div class="row justify-content-center mt-4">
    <div class="col-md-6">
        <div class="card rounded-0 shadow-sm border-0 border-top border-danger border-3">
            <div class="card-body text-center p-5">
                <i class="fa-solid fa-triangle-exclamation text-danger fa-4x mb-3"></i>
                <h4 class="mb-3">¿Estás seguro de eliminar este registro?</h4>
                <p class="text-muted mb-4">
                    Estás a punto de eliminar este registro de <strong>{model_name}</strong>.<br>
                    Esta acción no se puede deshacer.
                </p>

                <form method="post">
                    {{% csrf_token %}}
                    <div class="d-flex justify-content-center gap-2">
                        <a href="{{% url 'backend:{model_lower}_list' %}}" class="btn btn-light border rounded-0 px-4">Cancelar</a>
                        <button type="submit" class="btn btn-danger rounded-0 px-4">Sí, eliminar</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{{% endblock %}}
"""

for model_name, verbose_name, fields in models:
    model_lower = model_name.lower()
    
    # List template logic
    headers = '\n                '.join([f'<th>{f.replace("_", " ").title()}</th>' for f in fields])
    columns = '\n                '.join([f'<td>{{{{ item.{f} }}}}</td>' for f in fields])
    
    with open(os.path.join(template_dir, f'{model_lower}_list.html'), 'w', encoding='utf-8') as f:
        f.write(list_template.format(model_name=model_name, verbose_name=verbose_name, model_lower=model_lower, headers=headers, columns=columns))
        
    with open(os.path.join(template_dir, f'{model_lower}_form.html'), 'w', encoding='utf-8') as f:
        f.write(form_template.format(model_name=model_name, model_lower=model_lower))
        
    with open(os.path.join(template_dir, f'{model_lower}_confirm_delete.html'), 'w', encoding='utf-8') as f:
        f.write(delete_template.format(model_name=model_name, model_lower=model_lower))

print("Templates generated successfully!")

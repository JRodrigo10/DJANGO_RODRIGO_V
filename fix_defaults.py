import os
import re

filepath = 'backend/models.py'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Add default=0.00 to DecimalFields missing it
content = re.sub(r'DecimalField\(max_digits=(\d+),\s*decimal_places=(\d+)\)', 
                 r'DecimalField(max_digits=\1, decimal_places=\2, default=0.00)', content)

# Add default=1 to IntegerField missing it
content = re.sub(r'IntegerField\(\)', r'IntegerField(default=1)', content)

# Add null=True, blank=True to CharFields missing it, except DNI, RUC, etc. if possible
# Actually, the user's models.py can just be updated to have these defaults
content = content.replace("direccion_envio = models.CharField(max_length=255)", "direccion_envio = models.CharField(max_length=255, default='-')")
content = content.replace("telefono_contacto = models.CharField(max_length=20)", "telefono_contacto = models.CharField(max_length=20, default='-')")
content = content.replace("metodo_envio = models.CharField(max_length=50)", "metodo_envio = models.CharField(max_length=50, default='-')")
content = content.replace("codigo_pedido = models.CharField(max_length=20, unique=True)", "codigo_pedido = models.CharField(max_length=20, unique=True, null=True, blank=True)")
content = content.replace("transaccion_id = models.CharField(max_length=100, unique=True)", "transaccion_id = models.CharField(max_length=100, unique=True, null=True, blank=True)")
content = content.replace("metodo = models.CharField(max_length=50)", "metodo = models.CharField(max_length=50, default='-')")
content = content.replace("nombre = models.CharField(max_length=100)", "nombre = models.CharField(max_length=100, default='-')")
content = content.replace("descripcion = models.TextField()", "descripcion = models.TextField(default='-')")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

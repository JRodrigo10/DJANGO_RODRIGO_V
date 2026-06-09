from django.conf import settings
from django.db import models
from django.utils.timezone import now
import uuid


class persona(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        related_name='backend_persona',
        verbose_name="Usuario",
        on_delete=models.CASCADE,
    )
    dni = models.CharField(max_length=20, unique=True, verbose_name="DNI")
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    direccion = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dirección")

    class Meta:
        verbose_name = "Persona"
        verbose_name_plural = "Personas"

    def __str__(self):
        u = self.usuario
        nombre = f"{u.first_name} {u.last_name}".strip()
        if nombre:
            return f"{nombre} ({u.username})"
        return u.username


class Categoria(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100, unique=True, null=True, blank=True)
    descripcion = models.TextField(blank=True)
    estado = models.BooleanField(default=True)
    imagen = models.ImageField(max_length=255, upload_to='categorias/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(default=now)

    def __str__(self):
        return self.nombre


class Marca(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100, unique=True, null=True, blank=True)
    marca = models.CharField(max_length=100, blank=True, null=True)
    estado = models.BooleanField(default=True)
    pais_origen = models.CharField(max_length=100, blank=True, null=True)
    fecha_fundacion = models.DateField(blank=True, null=True)
    sitio_web = models.URLField(blank=True, null=True)
    destacados = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre


class Proveedor(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id_persona = models.ForeignKey(
        persona,
        related_name='proveedores',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name="Persona",
    )
    ruc = models.CharField(max_length=20, unique=True, null=True, blank=True)
    telefono_empresa = models.CharField(max_length=20, blank=True, null=True)
    direccion_empresa = models.CharField(max_length=255, blank=True, null=True)
    fecha_registro = models.DateTimeField(default=now)
    estado = models.BooleanField(default=True)

    def __str__(self):
        if self.ruc:
            return f"Proveedor {self.ruc}"
        if self.id_persona_id:
            return f"Proveedor - {self.id_persona}"
        return f"Proveedor {self.id}"


class Descuento(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100, default='-')
    descripcion = models.TextField(default='-')
    porcentaje = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    limite_uso = models.IntegerField(default=1)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100, default='-')
    descripcion = models.TextField(default='-')
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    stock = models.IntegerField(default=1)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    estado = models.BooleanField(default=True)
    categoria = models.ForeignKey(Categoria, related_name='productos', null=True, blank=True, on_delete=models.CASCADE)
    marca = models.ForeignKey(Marca, null=True, blank=True, on_delete=models.CASCADE)
    proveedor = models.ForeignKey(Proveedor, null=True, blank=True, on_delete=models.CASCADE)
    descuento = models.ForeignKey(Descuento, blank=True, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre


class Carrito(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    persona = models.ForeignKey(persona, related_name='carritos', null=True, blank=True, on_delete=models.CASCADE)
    creado = models.DateTimeField(default=now)
    estado = models.CharField(max_length=20, default='activo')
    actualizado = models.DateTimeField(auto_now=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"Carrito de {self.persona}"


class DetalleCarrito(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    carrito = models.ForeignKey(Carrito, null=True, blank=True, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, null=True, blank=True, on_delete=models.CASCADE)
    cantidad = models.IntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    fecha_agregado = models.DateTimeField(default=now)

    class Meta:
        unique_together = ('carrito', 'producto')

    def __str__(self):
        return f"{self.producto} x {self.cantidad}"


class Pedido(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    persona = models.ForeignKey(persona, related_name='pedidos', null=True, blank=True, on_delete=models.CASCADE)
    direccion_envio = models.CharField(max_length=255, default='-')
    telefono_contacto = models.CharField(max_length=20, default='-')
    metodo_envio = models.CharField(max_length=50, default='-')
    fecha = models.DateTimeField(default=now)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    estado = models.CharField(max_length=20, default='pendiente')
    observaciones = models.TextField(blank=True, null=True)
    codigo_pedido = models.CharField(max_length=20, unique=True, null=True, blank=True)

    def __str__(self):
        return f"Pedido {self.id} - {self.persona}"


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, null=True, blank=True, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, null=True, blank=True, on_delete=models.CASCADE)
    cantidad = models.IntegerField(default=1)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    descuento = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    class Meta:
        unique_together = ('pedido', 'producto')

    def __str__(self):
        return f"{self.producto} x {self.cantidad}"


class Pago(models.Model):
    pedido = models.ForeignKey(Pedido, null=True, blank=True, on_delete=models.CASCADE)
    estado = models.CharField(max_length=20, default='pendiente')
    transaccion_id = models.CharField(max_length=100, unique=True, null=True, blank=True)
    monto = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    metodo = models.CharField(max_length=50, default='-')
    fecha = models.DateTimeField(default=now)

    def __str__(self):
        if self.pedido_id:
            return f"Pago {self.pk} - Pedido {self.pedido_id}"
        return f"Pago {self.pk}"


class detalle_pago(models.Model):
    pago = models.ForeignKey(Pago, null=True, blank=True, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, null=True, blank=True, on_delete=models.CASCADE)
    cantidad = models.IntegerField(default=1)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    descuento = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    estado = models.CharField(max_length=20, default='pendiente')

    class Meta:
        unique_together = ('pago', 'producto')

    def __str__(self):
        return f"{self.producto} x {self.cantidad}"

from django.db import models
from django.contrib.auth.models import User
import uuid
import uuid

# Create your models here.

class Persona(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='persona', verbose_name="Usuario")
    dni = models.CharField(max_length=20, unique=True, verbose_name="DNI")
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    direccion = models.CharField(max_length=255, blank=True, null=True, verbose_name="Dirección")

    class Meta:
        verbose_name = "Persona"
        verbose_name_plural = "Personas"

    def __str__(self):
        return f"{self.usuario.first_name} {self.usuario.last_name} ({self.usuario.username})"

class Section(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    persona_responsable = models.ForeignKey(Persona, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Persona Responsable", related_name='secciones')
    title = models.CharField(max_length=200, verbose_name="Título")
    content = models.TextField(verbose_name="Contenido")
    image = models.ImageField(upload_to='landing_images/', blank=True, null=True, verbose_name="Imagen")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")

    class Meta:
        ordering = ['order']
        verbose_name = "Sección"
        verbose_name_plural = "Secciones"

    def __str__(self):
        return self.title

class ElementoSeccion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    seccion = models.ForeignKey(Section, on_delete=models.CASCADE, related_name='elementos', verbose_name="Sección a la que pertenece")
    titulo = models.CharField(max_length=200, verbose_name="Título del Elemento")
    descripcion = models.TextField(verbose_name="Descripción", blank=True, null=True)
    imagen = models.ImageField(upload_to='elementos_seccion/', blank=True, null=True, verbose_name="Imagen")
    orden = models.PositiveIntegerField(default=0, verbose_name="Orden de aparición")

    class Meta:
        ordering = ['orden']
        verbose_name = "Elemento de Sección"
        verbose_name_plural = "Elementos de Secciones"

    def __str__(self):
        return f"{self.seccion.title} - {self.titulo}"

class Marca(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    registrada_por = models.ForeignKey(Persona, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Registrada por", related_name='marcas')
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Marca")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")

    class Meta:
        verbose_name = "Marca"
        verbose_name_plural = "Marcas"

    def __str__(self):
        return self.nombre


class Gaseosa(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    agregada_por = models.ForeignKey(Persona, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Agregada por", related_name='gaseosas')
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Gaseosa")
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name="gaseosas", verbose_name="Marca")
    sabor = models.CharField(max_length=50, verbose_name="Sabor Principal")
    precio = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Precio")
    imagen = models.ImageField(upload_to='gaseosas_images/', blank=True, null=True, verbose_name="Imagen")
    disponible = models.BooleanField(default=True, verbose_name="Disponible")

    class Meta:
        verbose_name = "Gaseosa"
        verbose_name_plural = "Gaseosas"

    def __str__(self):
        return f"{self.nombre} - {self.marca.nombre}"

class Contacto(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    persona = models.ForeignKey(Persona, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Persona que Contacta", related_name='contactos')
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Cliente", blank=True, null=True)
    email = models.EmailField(verbose_name="Correo Electrónico", blank=True, null=True)
    mensaje = models.TextField(verbose_name="Mensaje")
    fecha_envio = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Envío")

    class Meta:
        verbose_name = "Mensaje de Contacto"
        verbose_name_plural = "Mensajes de Contacto"
        ordering = ['-fecha_envio']

    def __str__(self):
        if self.persona:
            return f"Mensaje de {self.persona} - {self.fecha_envio.strftime('%d/%m/%Y')} "
        return f"Mensaje de {self.nombre} - {self.fecha_envio.strftime('%d/%m/%Y')} "


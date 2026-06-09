from django.db import models
import uuid
from landing.models import User

class permiso(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    estado = models.CharField(max_length=20, default='pendiente')   
    descripcion = models.TextField(verbose_name="Descripción", blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    fecha_permiso = models.DateTimeField(auto_now_add=True)
    tipo_permiso = models.OneToOneField(detalle_permiso, related_name='detalle_permiso', verbose_name="Usuario")

class detalle_permiso(models.Model):
    id_permiso = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    descripcion = models.TextField(blank=True)
    estado = models.CharField(max_length=20, default='pendiente')
    permiso_confirmado = models.TextField(blank=True)  
    rol = models.OneToOneField(roles, related_name='roles', verbose_name="roles")

class roles(models.Model):
    id_roles = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tipo_roles = models.ForeignKey(detalle_roles, related_name='backend_roles')
    estado = models.CharField(max_length=20, default='pendiente')
    descripcion = models.TextField(blank=True)

class detalle_roles(models.Model):
    id_detalle_roles = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.OneToOneField(User, related_name='persona', verbose_name="Usuario")

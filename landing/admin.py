from django.contrib import admin
from .models import Persona, Section, ElementoSeccion, Marca, Gaseosa, Contacto

@admin.register(Persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'dni', 'telefono')
    search_fields = ('usuario__username', 'usuario__first_name', 'usuario__last_name', 'dni')

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'persona_responsable')
    list_editable = ('order',)
    search_fields = ('title', 'content')

@admin.register(ElementoSeccion)
class ElementoSeccionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'seccion', 'orden')
    list_filter = ('seccion',)
    list_editable = ('orden',)
    search_fields = ('titulo', 'descripcion')

@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'registrada_por')
    search_fields = ('nombre', 'descripcion')

@admin.register(Gaseosa)
class GaseosaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'marca', 'sabor', 'precio', 'disponible', 'agregada_por')
    list_filter = ('marca', 'disponible', 'sabor')
    search_fields = ('nombre', 'sabor')

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ('mostrar_quien_contacta', 'fecha_envio')
    list_filter = ('fecha_envio',)
    search_fields = ('nombre', 'email', 'mensaje', 'persona__usuario__username')

    def mostrar_quien_contacta(self, obj):
        if obj.persona:
            return f"Usuario: {obj.persona.usuario.username}"
        return f"Cliente: {obj.nombre}"
    mostrar_quien_contacta.short_description = 'Tipo de Contacto / Nombre'

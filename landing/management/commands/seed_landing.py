from django.core.management.base import BaseCommand

from landing.models import Section


class Command(BaseCommand):
    help = "Crea 6 secciones base para el landing de gaseosas."

    def handle(self, *args, **options):
        base_sections = [
            ("Linea Clasica", "Nuestra linea clasica incluye sabores cola, naranja y limon, con la receta original que nos representa desde hace 20 anos."),
            ("Nuevos Sabores", "Cada temporada lanzamos sabores especiales con frutas tropicales y ediciones de coleccion para eventos de la marca."),
            ("Historia de la Marca", "Nacimos como una empresa familiar y hoy distribuimos bebidas gaseosas en todo el pais manteniendo calidad constante."),
            ("Compromiso Ambiental", "Trabajamos con botellas reciclables, rutas de distribucion optimizadas y programas de reciclaje con comercios aliados."),
            ("Canales de Venta", "Atendemos autoservicios, restaurantes, tiendas de conveniencia y venta directa a mayoristas con precios competitivos."),
            ("Atencion al Cliente", "Nuestro equipo de soporte resuelve pedidos, facturas y seguimiento de entregas para clientes empresariales y retail."),
        ]

        for order, data in enumerate(base_sections, start=1):
            title, content = data
            Section.objects.get_or_create(
                order=order,
                defaults={"title": title, "content": content},
            )

        self.stdout.write(self.style.SUCCESS("Secciones base creadas/verificadas correctamente."))

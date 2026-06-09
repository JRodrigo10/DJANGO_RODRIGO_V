import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from landing.models import Section

Section.objects.all().delete()

data = [
    {
        'title': 'Prototipo',
        'content': 'Te presentamos el prototipo de nuestra nueva botella ecológica y ergonómica. Diseñada con tecnología de retención de carbonatación (gas) por más tiempo, se adapta perfectamente a tu mano mientras mantiene nuestra espectacular y vibrante bebida a la temperatura perfecta.',
        'order': 1
    },
    {
        'title': 'Evidencia',
        'content': 'Los datos no mienten. Llevamos a cabo más de 10,000 pruebas de sabor a ciegas en toda la región y logramos un 92% de preferencia frente a nuestros competidores principales. La evidencia visual y estadística del éxito de esta nueva fórmula demuestra que nuestros sabores neón llegaron para quedarse.',
        'order': 2
    },
    {
        'title': 'Misión y Visión',
        'content': 'NUESTRA MISIÓN:\nRefrescar el mundo creando momentos electrizantes y llenos de alegría, fusionando tecnología de sabor avanzada con ingredientes de la más alta calidad.\n\nNUESTRA VISIÓN:\nSer reconocidos en 2030 como la marca de bebidas gasificadas líder en innovación sostenible, revolucionando la manera en que la gente experimenta una simple gaseosa.',
        'order': 3
    },
    {
        'title': 'Acerca de',
        'content': 'Burbuja.Sabor nació del sueño de un equipo de emprendedores que querían desafiar lo convencional en el mercado de bebidas. Hoy, somos una empresa pionera y vibrante, comprometida en llevar colores neón y experiencias disonantes a los paladares más exigentes, rompiendo siempre los moldes aburridos de la industria.',
        'order': 4
    }
]

for item in data:
    Section.objects.create(**item)

print("Nuevas secciones creadas con éxito.")

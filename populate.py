import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from landing.models import Section

Section.objects.all().delete()

data = [
    {
        'title': 'Nuestra Historia',
        'content': 'Desde 1990, hemos estado mezclando los mejores sabores para crear la gaseosa perfecta. Nacidos en el corazón de la ciudad, Burbuja.Sabor ha evolucionado para convertirse en la bebida favorita de las nuevas generaciones, manteniendo siempre nuestra receta secreta original.',
        'order': 1
    },
    {
        'title': 'Nuestros Sabores',
        'content': 'Contamos con una amplia variedad de opciones para todos los gustos:\n\n- Citrus Neón: Explosión de naranja y limón.\n- Berry Blast: Fresas y arándanos silvestres.\n- Cola Clásica: El sabor de siempre, como nunca.\n- Manzana Verde Intensa: Un toque ácido y refrescante.',
        'order': 2
    },
    {
        'title': 'Calidad Premium',
        'content': 'Seleccionamos cuidadosamente nuestros ingredientes, utilizando agua purificada de manantial y extractos 100% naturales. Nuestro compromiso es ofrecerte una bebida refrescante sin exceso de azúcares y sin conservadores artificiales.',
        'order': 3
    },
    {
        'title': 'Sostenibilidad',
        'content': 'Nos importa profundamente nuestro planeta. Nuestras botellas están hechas con material 100% reciclado y hemos reducido nuestra huella de carbono en un 40% durante la última década. Creemos que una gran empresa debe ser el motor de un futuro limpio.',
        'order': 4
    },
    {
        'title': 'Últimas Noticias',
        'content': '¡Estamos de lanzamiento! Próximamente anunciaremos nuestro nuevo sabor Misterio Tropical. Síguenos en nuestras redes sociales para ser de los primeros en probar esta nueva experiencia de Burbuja.Sabor y participar en sorteos increíbles.',
        'order': 5
    },
    {
        'title': 'Contáctanos',
        'content': '¿Quieres distribuir nuestras gaseosas o tienes alguna consulta?\nEscríbenos a: contacto@burbujasabor.com\nLlámanos al: +01 8000 555 1234\nO visítanos en: Av. Principal 456, Ciudad Capital.',
        'order': 6
    }
]

for item in data:
    Section.objects.create(**item)

print("Datos creados correctamente.")

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from backend.models import persona


class Command(BaseCommand):
    help = "Crea 2 personas de ejemplo en backend (sin usar landing)."

    def handle(self, *args, **options):
        User = get_user_model()
        sample_personas = [
            {
                "username": "maria.lopez",
                "first_name": "Maria",
                "last_name": "Lopez",
                "dni": "12345678",
                "telefono": "999111222",
                "direccion": "Av. Principal 123, Lima",
            },
            {
                "username": "carlos.ruiz",
                "first_name": "Carlos",
                "last_name": "Ruiz",
                "dni": "87654321",
                "telefono": "999333444",
                "direccion": "Calle Los Olivos 456, Arequipa",
            },
        ]

        for data in sample_personas:
            user, user_created = User.objects.get_or_create(
                username=data["username"],
                defaults={
                    "first_name": data["first_name"],
                    "last_name": data["last_name"],
                    "email": f"{data['username']}@ejemplo.com",
                },
            )
            if user_created:
                user.set_password("demo1234")
                user.save()

            backend_persona, created = persona.objects.get_or_create(
                usuario=user,
                defaults={
                    "dni": data["dni"],
                    "telefono": data["telefono"],
                    "direccion": data["direccion"],
                },
            )

            action = "creada" if created else "ya existia"
            self.stdout.write(
                self.style.SUCCESS(
                    f"Persona {action}: {data['first_name']} {data['last_name']} (DNI {data['dni']})"
                )
            )

        self.stdout.write(self.style.SUCCESS("Listo. Personas cargadas solo en backend."))

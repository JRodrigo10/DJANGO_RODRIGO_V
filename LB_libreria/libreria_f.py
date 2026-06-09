class Libreria(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre
    def ingreso_correcto(self):
        return True
from django.db import models

# Create your models here.
class Rol(models.Model):
    ROLES = (('1', 'Docente'),('2', 'Estudiante'), ('3', 'Administrativo'),)
    nombre = models.CharField(max_length=50, choices=ROLES, unique=True)
    def __str__(self):
        return self.get_nombre_display()

class Persona(models.Model):
    cedula= models.CharField(max_length=10, blank=True, null=True, unique=True)
    nombre = models.CharField(max_length=100)
    apellido1 = models.CharField(max_length=20)
    apellido2 = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} - {self.rol}"

class ActividadExtracurricular(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre
from django.db import models
from django.utils import timezone

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Pelicula(models.Model):
    titulo = models.CharField(max_length=200)
    anio = models.IntegerField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    precio_alquiler = models.DecimalField(max_digits=6, decimal_places=2)
    disponible = models.BooleanField(default=True) 

    def __str__(self):
        return self.titulo
    
    class Meta:
        verbose_name = "Película"
        verbose_name_plural = "Películas"

       


class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    email = models.EmailField()

    def __str__(self):
        return self.nombre


class Alquiler(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)
    fecha_alquiler = models.DateField(auto_now_add=True)
    pagado = models.BooleanField(default=False)
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    fecha_alquiler = models.DateTimeField(default=timezone.now)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.cliente} - {self.pelicula}"
    class Meta:
        verbose_name = "Alquiler"
        verbose_name_plural = "Alquileres"
from django.db import models
from django.utils import timezone

class LoginIntento(models.Model):
    usuario = models.CharField(max_length=100)
    fecha = models.DateTimeField(auto_now_add=True)
    exitoso = models.BooleanField(default=False)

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
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('pagado', 'Pagado'),
        ('anulado', 'Anulado'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)

    estado = models.CharField(max_length=10, choices=ESTADOS, default='pendiente')

    precio = models.DecimalField(max_digits=6, decimal_places=2)

    fecha_alquiler = models.DateTimeField(default=timezone.now)
    fecha_pago = models.DateTimeField(null=True, blank=True)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if self.estado == 'pagado' and not self.fecha_pago:
            self.fecha_pago = timezone.now()
        super().save(*args, **kwargs)
    class Meta:
        verbose_name = "Alquiler"
        verbose_name_plural = "Alquileres"
from django.test import TestCase
from .models import Cliente, Pelicula, Categoria, Alquiler
from django.utils import timezone
from django.test import TestCase


class AlquilerTest(TestCase):

    def setUp(self):
        # Crear datos base
        self.categoria = Categoria.objects.create(nombre="Acción")
        self.pelicula = Pelicula.objects.create(
            titulo="Avatar",
            categoria=self.categoria,
            precio_alquiler=10.0,
            anio=2026,
            disponible=True
        )
        self.cliente = Cliente.objects.create(nombre="Juan")

    def test_crear_alquiler(self):
        alquiler = Alquiler.objects.create(
            cliente=self.cliente,
            pelicula=self.pelicula,
            precio=10.0,
            estado='pagado',
            fecha_alquiler=timezone.now()
        )

        # Verificar que se guardó correctamente
        self.assertEqual(alquiler.precio, 10.0)
        self.assertEqual(alquiler.cliente.nombre, "Juan")
        self.assertEqual(alquiler.pelicula.titulo, "Avatar")

class ClienteTest(TestCase):

    def test_creacion(self):
        c = Cliente.objects.create(nombre="Test")
        self.assertEqual(c.nombre, "Test")        
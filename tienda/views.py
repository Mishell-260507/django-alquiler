import random
import csv
import datetime

from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Avg
from django.views.generic import DetailView
from django.contrib.auth.decorators import user_passes_test
from django.db import transaction

from .models import Alquiler, Cliente, Pelicula, Categoria
from .forms import SimulacionForm, AlquilerForm


#  VALIDACIÓN DE SUPERVISOR 
def es_supervisor(user):
    return user.groups.filter(name='supervisor').exists()


@user_passes_test(es_supervisor)
def simulacion_ventas(request):
    return HttpResponse("Solo supervisores")


class PeliculaDetailView(DetailView):
    model = Pelicula

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        pelicula = self.object
        context['veces_alquilada'] = pelicula.alquiler_set.count()
        return context



def ticket_promedio():
    return Alquiler.objects.filter(estado='pagado').aggregate(
        promedio=Avg('precio')
    )


def exportar_ventas_csv(request):
    filename = "ventas_" + str(datetime.date.today()) + ".csv"
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'

    writer = csv.writer(response)
    writer.writerow(['Fecha', 'Cliente', 'Película', 'Categoría', 'Precio'])

    ventas = Alquiler.objects.filter(estado='pagado')

    for v in ventas:
        writer.writerow([
            v.fecha_alquiler,
            v.cliente.nombre,
            v.pelicula.titulo,
            v.pelicula.categoria.nombre,
            v.precio
        ])

    return response


def simular_ventas(request):
    if request.method == 'POST':
        form = SimulacionForm(request.POST)

        if form.is_valid():
            cantidad = form.cleaned_data['cantidad']
            precio_min = form.cleaned_data['precio_min']
            precio_max = form.cleaned_data['precio_max']

            Alquiler.objects.filter(estado='pagado').delete()

            clientes = list(Cliente.objects.all())
            peliculas = list(Pelicula.objects.all())

            for _ in range(cantidad):
                cliente = random.choice(clientes)
                pelicula = random.choice(peliculas)

                precio_random = round(random.uniform(precio_min, precio_max), 2)

                Alquiler.objects.create(
                    cliente=cliente,
                    pelicula=pelicula,
                    precio=precio_random,
                    estado='pagado',
                    fecha_alquiler=timezone.now()
                )

            return redirect('ventas')
    else:
        form = SimulacionForm()

    return render(request, 'tienda/simular.html', {'form': form})


def inicio(request):
    return render(request, 'tienda/inicio.html')


def lista_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'tienda/peliculas.html', {'peliculas': peliculas})



def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'tienda/clientes.html', {'clientes': clientes})


def lista_alquileres(request):
    alquileres = Alquiler.objects.all().order_by('-fecha_alquiler')
    return render(request, 'tienda/alquileres.html', {'alquileres': alquileres})


def crear_alquiler(request):
    if request.method == 'POST':
        form = AlquilerForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                alquiler = form.save()
                pelicula = alquiler.pelicula

                if not pelicula.disponible:
                    raise Exception("No disponible")

                pelicula.disponible = False
                pelicula.save()

            return redirect('lista_alquileres')
    else:
        form = AlquilerForm()

    return render(request, 'tienda/alquiler_form.html', {'form': form})


def devolver_pelicula(request, alquiler_id):
    alquiler = get_object_or_404(Alquiler, id=alquiler_id)

    pelicula = alquiler.pelicula
    pelicula.disponible = True
    pelicula.save()

    alquiler.estado = 'pagado'
    alquiler.fecha_devolucion = timezone.now()
    alquiler.save()

    return redirect('lista_alquileres')


def marcar_pagado(request, alquiler_id):
    alquiler = get_object_or_404(Alquiler, id=alquiler_id)
    alquiler.estado = 'pagado'
    alquiler.save()
    return redirect('lista_alquileres')


def ventas(request):
    categoria_id = request.GET.get('categoria')

    ventas = Alquiler.objects.filter(estado='pagado')

    if categoria_id:
        ventas = ventas.filter(pelicula__categoria_id=categoria_id)

    total = sum(v.precio for v in ventas)

    categorias = Categoria.objects.all()

    return render(request, 'tienda/ventas.html', {
        'ventas': ventas,
        'total': total,
        'categorias': categorias
    })
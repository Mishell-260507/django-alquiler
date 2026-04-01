import random
from django.http import HttpResponse
from django.utils import timezone
from django.shortcuts import render, redirect
from .models import Alquiler, Cliente, Pelicula
from .forms import SimulacionForm
import csv
import datetime


def exportar_ventas_csv(request):
    filename = "ventas_" + str(datetime.date.today()) + ".csv"
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="ventas.csv"'

    writer = csv.writer(response)

    writer.writerow(['Fecha', 'Cliente', 'Película', 'Categoría', 'Precio'])

    ventas = Alquiler.objects.filter(pagado=True)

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

            Alquiler.objects.filter(pagado=True).delete()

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
                    pagado=True,
                    fecha_alquiler=timezone.now()
                )

            return redirect('ventas')
    else:
        form = SimulacionForm()

    return render(request, 'tienda/simular.html', {'form': form}) 


def inicio(request):
    return HttpResponse("Bienvenido al sistema de alquiler 🎬")


def lista_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'tienda/peliculas.html', {'peliculas': peliculas})


def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'tienda/clientes.html', {'clientes': clientes})

from .models import Alquiler

from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Pelicula, Cliente, Alquiler
from .forms import AlquilerForm


def inicio(request):
    return HttpResponse("Bienvenido al sistema de alquiler 🎬")


def lista_peliculas(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'tienda/peliculas.html', {'peliculas': peliculas})


def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'tienda/clientes.html', {'clientes': clientes})


def lista_alquileres(request):
    alquileres = Alquiler.objects.all()
    return render(request, 'tienda/alquileres.html', {'alquileres': alquileres})


def lista_alquileres(request):
    alquileres = Alquiler.objects.all().order_by('-fecha_alquiler')
    return render(request, 'tienda/alquileres.html', {'alquileres': alquileres})


def crear_alquiler(request):
    if request.method == 'POST':
        form = AlquilerForm(request.POST)
        if form.is_valid():
            alquiler = form.save()

            pelicula = alquiler.pelicula
            pelicula.disponible = False
            pelicula.save()

            return redirect('lista_alquileres')
    else:
        form = AlquilerForm()

    return render(request, 'tienda/alquiler_form.html', {'form': form})



from django.shortcuts import get_object_or_404

from django.utils import timezone

def devolver_pelicula(request, alquiler_id):
    alquiler = get_object_or_404(Alquiler, id=alquiler_id)

    pelicula = alquiler.pelicula
    pelicula.disponible = True
    pelicula.save()

    alquiler.pagado = True
    alquiler.fecha_devolucion = timezone.now()  
    alquiler.save()

    return redirect('lista_alquileres')

def ventas(request):
    ventas = Alquiler.objects.filter(pagado=True)

    total = sum(v.precio for v in ventas)

    return render(request, 'tienda/ventas.html', {
        'ventas': ventas,
        'total': total
    })

def marcar_pagado(request, alquiler_id):
    alquiler = get_object_or_404(Alquiler, id=alquiler_id)
    alquiler.pagado = True
    alquiler.save()
    return redirect('lista_alquileres')

from .models import Categoria

def ventas(request):
    categoria_id = request.GET.get('categoria')

    ventas = Alquiler.objects.filter(pagado=True)

    #  FILTRO POR CATEGORÍA
    if categoria_id:
        ventas = ventas.filter(pelicula__categoria_id=categoria_id)

    total = sum(v.precio for v in ventas)

    categorias = Categoria.objects.all()

    return render(request, 'tienda/ventas.html', {
        'ventas': ventas,
        'total': total,
        'categorias': categorias
    })
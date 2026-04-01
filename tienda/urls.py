from django.urls import path
from .views import inicio, lista_peliculas, lista_clientes, lista_alquileres
from .views import crear_alquiler
from . import views

urlpatterns = [
    path('', inicio),
    path('peliculas/', lista_peliculas),
    path('clientes/', lista_clientes),
    path('alquileres/', lista_alquileres, name='lista_alquileres'),
    path('alquileres/nuevo/', views.crear_alquiler, name='crear_alquiler'),
    path('devolver/<int:alquiler_id>/', views.devolver_pelicula, name='devolver_pelicula'),
    path('ventas/', views.ventas, name='ventas'),
    path('alquiler/<int:alquiler_id>/pagar/', views.marcar_pagado, name='marcar_pagado'),
    path('ventas/simular/', views.simular_ventas, name='simular_ventas'),
    path('ventas/exportar/', views.exportar_ventas_csv, name='exportar_ventas'),
]
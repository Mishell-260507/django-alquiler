from django.urls import path
from .views import (
    inicio, lista_peliculas, lista_clientes, lista_alquileres,
    crear_alquiler, devolver_pelicula, ventas, marcar_pagado,
    simulacion_ventas
)
from . import views
from django.contrib import admin

urlpatterns = [
    path('', inicio),
    path('admin/', admin.site.urls),
    path('peliculas/', lista_peliculas),
    path('clientes/', lista_clientes),
    path('alquileres/', lista_alquileres, name='lista_alquileres'),
    path('alquileres/nuevo/', crear_alquiler, name='crear_alquiler'),
    path('devolver/<int:alquiler_id>/', devolver_pelicula, name='devolver_pelicula'),
    path('ventas/', ventas, name='ventas'),
    path('alquiler/<int:alquiler_id>/pagar/', marcar_pagado, name='marcar_pagado'),

    path('simulacion/', simulacion_ventas, name='simulacion'),

    # (si ya tenías esto, déjalo)
    path('ventas/simular/', views.simular_ventas, name='simular_ventas'),
    path('ventas/exportar/', views.exportar_ventas_csv, name='exportar_ventas'),
]
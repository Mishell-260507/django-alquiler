from django.contrib import admin
from .models import Categoria, Pelicula, Cliente, Alquiler

@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'disponible')
    list_filter = ('categoria', 'disponible')
    search_fields = ('titulo',)

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre',)

@admin.register(Alquiler)
class AlquilerAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'pelicula', 'precio', 'pagado')
    list_filter = ('pagado',)
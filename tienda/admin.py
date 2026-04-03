from django.contrib import admin
from .models import Categoria, Pelicula, Cliente, Alquiler

@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'disponible')
    list_filter = ('categoria', 'disponible')
    search_fields = ('titulo',)

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'total_gastado']

    def total_gastado(self, obj):
        return sum(a.precio for a in obj.alquiler_set.all())

@admin.register(Alquiler)
class AlquilerAdmin(admin.ModelAdmin):
    list_display = ['cliente', 'pelicula', 'estado', 'fecha_alquiler', 'precio']
    list_filter = ['estado']
    search_fields = ['cliente__nombre', 'pelicula__titulo']

    def get_readonly_fields(self, request, obj=None):
        if obj and obj.estado == 'pagado':
            return ['cliente', 'pelicula', 'precio']
        return []

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre']    


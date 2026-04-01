#  Sistema de Alquiler de Películas (Django)

Aplicación web desarrollada con Django para la gestión de alquileres de películas, clientes y ventas.  
Incluye validaciones, reportes, simulación de ventas y exportación de datos.

---

##  Descripción

Este sistema permite:

- Registrar categorías de películas
- Gestionar películas disponibles
- Registrar clientes
- Realizar alquileres
- Controlar disponibilidad de películas
- Registrar devoluciones
- Generar ventas (alquileres pagados)
- Filtrar ventas por categoría
- Simular ventas con precios aleatorios
- Exportar ventas a CSV
- Ejecutar pruebas automáticas

---

##  Tecnologías utilizadas

- Python 3.14.3
- Django
- SQLite
- HTML / CSS

---

##  Estructura del proyecto

django-alquiler/
├── manage.py # Comando principal de Django
├── README.md # Documentación del proyecto
├── requirements.txt # Dependencias
├── db.sqlite3 # Base de datos local
├── alquiler_site/ # Configuración del proyecto
├── tienda/ # Aplicación principal
│ ├── models.py # Modelos (Categoria, Pelicula, Cliente, Alquiler)
│ ├── views.py # Lógica del sistema
│ ├── forms.py # Formularios
│ ├── admin.py # Panel de administración
│ ├── tests.py # Pruebas automáticas
│ └── urls.py # Rutas de la app
└── templates/ # Plantillas HTML


---

## Requisitos

- Python 3.x
- pip
- Virtualenv (recomendado)

---

##  Instalación y configuración

1. Clonar el repositorio:

```bash
git clone <URL_DEL_REPO>
cd django-alquiler

Crear entorno virtual:
python -m venv .venv

Activar entorno virtual:
.venv\Scripts\activate

Instalar dependencias:
pip install -r requirements.txt

Aplicar migraciones:
python manage.py migrate

Crear superusuario:
python manage.py createsuperuser

Ejecutar el proyecto:
python manage.py runserver

Abrir en navegador:
http://127.0.0.1:8000/

Ejecutar pruebas: 
python manage.py test


Funcionalidades implementadas

✔ CRUD de películas, clientes y categorías
✔ Registro de alquileres
✔ Control de disponibilidad de películas
✔ Validación: no duplicar alquiler el mismo día
✔ Botón de devolución de películas
✔ Reporte de ventas por categoría
✔ Simulación de ventas con rango de precios
✔ Exportación de ventas a CSV
✔ Pruebas automáticas con Django

Reglas de negocio
Una película no puede alquilarse si no está disponible
Al alquilar, la película pasa a no disponible
Al devolver, vuelve a disponible
Una venta = alquiler con pagado=True
No se permite duplicar alquiler del mismo cliente, misma película y misma fecha
Exportación de datos

El sistema permite descargar un archivo .csv con:

Fecha
Cliente
Película
Categoría
Precio


Proyecto desarrollado como parte del curso de Diseño y Desarrollo de Soluciones IOT de la carrera Ingeniería de Software con Inteligencia Artificial.



#  Sistema de Alquiler de Películas (Django)

Aplicación web desarrollada con Django para la gestión de alquileres de películas, clientes y ventas.  
Proyecto académico enfocado en el uso de Django puro (sin frameworks externos) y buenas prácticas de desarrollo backend.

---

##  Información del Alumno

- Nombre: Katyusca Mishell Flores Torres  
- Código: 1601079  
- Token de entrega: KP1JJV6WK1TE  
- Rama: alumno/katyusca-mishell-flores-torres-KP1J  

---

##  Objetivo del Proyecto

Desarrollar un sistema completo utilizando Django que permita gestionar:

- Películas
- Clientes
- Alquileres
- Ventas

Aplicando conceptos reales de desarrollo como:
- ORM avanzado
- Seguridad
- Transacciones
- Testing
- Logging

---

##  Funcionalidades

###  Gestión principal
- Registro de clientes
- Registro de películas
- Registro de alquileres
- Control de disponibilidad de películas
- Devolución de películas

###  Ventas
- Marcar alquileres como pagados
- Visualización de ventas
- Cálculo de total vendido
- Exportación de ventas a CSV

###  Simulación
- Generación de ventas aleatorias
- Acceso restringido solo a supervisores

###  Interfaz
- Diseño limpio con CSS
- Navegación con menú superior
- Página de inicio tipo landing

---

##  Seguridad

- Sistema de roles con grupos:
  - **Cajero**
  - **Supervisor**
- Restricción de vistas mediante `user_passes_test`
- Permisos personalizados desde el admin

---

## Tecnologías utilizadas

- Python 3
- Django
- SQLite
- HTML + CSS

---

## Retos implementados

| Reto | Descripción |
|------|------------|
| 15 | Cálculo de ticket promedio con ORM |
| 38 | DetailView con métricas |
| 57 | Mejora de admin |
| 59 | Optimización del admin |
| 65 | Permisos por grupo |
| 66 | Restricción por rol (supervisor) |
| 69 | Seguridad en vistas |
| 76 | Uso de `transaction.atomic` |
| 89 | Testing con Django |
| 94 | Logging de errores |

---

## Testing

Ejecutar pruebas con:

```bash
python manage.py test
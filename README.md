# Task Manager CLI

Aplicación de consola en Python para la gestión de tareas, desarrollada como proyecto de portafolio para demostrar fundamentos de programación, estructura de proyecto y buenas prácticas.

## Tecnologías
- Python 3
- Git / GitHub

## Estado del proyecto
🚧 En desarrollo

-------------------------------------------------------

# Definición del problema
Necesitamos una aplicación de consola que permita a un usuario gestionar tareas de forma persistente.

# El sistema debe permitir:
- Crear tareas
- Ver todas las tareas
- Actualizar tareas
- Eliminar tareas
- Conservar los datos entre ejecuciones

# Definición del modelo de dominio
Primero definimos el objeto principal del sistema.

# Task - Tarea
- Id (Int) ----> Unico
- Titulo (str) ----> Not Null
- Descripcion (str) ----> Null
- Estado (bool) ----> False/True
- Fecha (str) ----> **/**/****

# Operaciones CRUD definidas
Formalizamos las operaciones:

# Crear tarea
- Recibe: título, descripción
- Genera: id automático, fecha, estado False

# Listar tareas
- Muestra todas las tareas
- Indica estado (pendiente / completada)

# Actualizar tarea
- Cambiar título
- Cambiar descripción
- Cambiar estado

# Eliminar tarea
- Eliminar por id

# Distribución de responsabilidades (muy importante)
- Carpeta	                  Responsabilidad
models           /	       Definir clases (Task)
services         /	     Lógica del negocio (CRUD)
storage          /	      Guardar y cargar datos
utils            /  	Utilidades (fechas, validaciones)
main.py	         /            Punto de entrada

# 
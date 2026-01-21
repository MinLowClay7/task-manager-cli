# Task Manager CLI
Aplicación de consola en Python para la gestión de tareas, desarrollada como proyecto de portafolio para demostrar fundamentos de programación, estructura de proyecto y buenas prácticas.

## Funcionalidades
- Crear tareas
- Listar tareas
- Marcar tareas como completadas
- Eliminar tareas
- Persistencia de datos en archivo JSON
- Interfaz de línea de comandos clara y validada

## Tecnologías utilizadas
- Python 3
- Programación Orientada a Objetos
- Manejo de archivos JSON
- Git & GitHub

## Estructura del proyecto
task-manager-cli/
│
├── models/ # Modelos del dominio
├── services/ # Lógica de negocio (CRUD)
├── storage/ # Persistencia de datos
├── utils/ # Funciones auxiliares
│
├── main.py # Punto de entrada
├── tasks.json # Archivo de datos
└── README.md

## Estado del proyecto
Version 1.0 (21/01/2026)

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

## ▶️ Cómo ejecutar el proyecto

1. Clonar el repositorio:
```bash
git clone https://github.com/TU_USUARIO/task-manager-cli.git
cd task-manager-cli 
```
2. Crear y activar entorno virtual:
```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows
```
3. Ejecutar la aplicación:
```bash
python main.py
```
# Luxury Time Inventory System

## Descripcion

Sistema de administracion de relojes exclusivos desarrollado con Django. El proyecto incluye panel administrativo personalizado con Jazzmin, modelo de inventario, busqueda por nombre, filtros por categoria, datos de prueba y documentacion academica del proceso SDLC y DevOps.

## Tecnologias

* Python
* Django
* Jazzmin
* SQLite
* Git
* GitHub

## Instalacion

1. Clonar o descargar el proyecto.
2. Ingresar a la carpeta principal:

```bash
cd luxurytime_project
```

3. Crear entorno virtual:

```bash
python -m venv .venv
```

4. Activar entorno virtual en Windows:

```bash
.venv\Scripts\activate
```

5. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecucion

1. Ingresar al directorio donde esta `manage.py`.
2. Ejecutar el servidor:

```bash
python manage.py runserver
```

3. Abrir el navegador en:

```text
http://127.0.0.1:8000/
```

4. Abrir el panel administrativo en:

```text
http://127.0.0.1:8000/admin/
```

## Migraciones

Crear migraciones:

```bash
python manage.py makemigrations
```

Aplicar migraciones:

```bash
python manage.py migrate
```

## Datos de Prueba

Ejecutar el comando:

```bash
python manage.py seed_relojes
```

Este comando crea cinco relojes de ejemplo: Rolex Submariner, Omega Speedmaster, Patek Philippe Nautilus, Audemars Piguet Royal Oak y Tag Heuer Carrera.

## Crear Superusuario

Ejecutar:

```bash
python manage.py createsuperuser
```

Para esta entrega se creo un usuario local de demostracion:

```text
Usuario: admin
Contrasena: Admin12345*
```

## Pruebas

Ejecutar:

```bash
python manage.py test
```

## Estructura Principal

```text
luxurytime_project/
├── inventario/
├── luxurytime_project/
├── evidencias/
├── db.sqlite3
├── manage.py
├── requirements.txt
├── README.md
├── ANALISIS.md
├── DISENO.md
├── DEVOPS.md
└── CONCLUSIONES.md
```

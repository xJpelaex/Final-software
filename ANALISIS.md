# ANALISIS DEL SISTEMA

## Contexto

Luxury Time requiere una aplicacion web para administrar el inventario de relojes exclusivos y de alta gama. El sistema se desarrolla como prototipo funcional con Django, SQLite y Jazzmin, aplicando fases del Ciclo de Vida del Software y practicas basicas de DevOps.

## Actores

### Administrador

* Gestiona el inventario.
* Registra nuevos relojes.
* Actualiza informacion.
* Elimina registros.
* Consulta reportes.

### Usuario Final

* Consulta informacion disponible.
* Visualiza catalogo.

## Requisitos Funcionales

1. El sistema debe permitir registrar relojes con codigo, nombre, categoria, precio, descripcion y fecha de creacion.
2. El sistema debe permitir editar la informacion de relojes existentes.
3. El sistema debe permitir eliminar relojes del inventario.
4. El sistema debe permitir consultar el listado completo de relojes.
5. El sistema debe permitir filtrar relojes por categoria.
6. El sistema debe permitir buscar relojes por nombre.
7. El sistema debe mostrar en el panel administrativo codigo, nombre, categoria, precio y fecha de creacion.
8. El sistema debe permitir al administrador ingresar mediante credenciales seguras.
9. El sistema debe cargar datos de prueba para validar el comportamiento del prototipo.

## Requisitos No Funcionales

1. Seguridad: el acceso al panel administrativo debe estar protegido por autenticacion de usuarios.
2. Disponibilidad: el sistema debe poder ejecutarse localmente para demostraciones academicas sin depender de servicios externos.
3. Usabilidad: el panel administrativo debe presentar busqueda, filtros y listados claros para facilitar la gestion del inventario.
4. Escalabilidad: el modelo y la arquitectura deben permitir incorporar nuevos campos, vistas o modulos de negocio.
5. Rendimiento: las consultas principales deben responder rapidamente en SQLite para el volumen esperado del prototipo.
6. Mantenibilidad: el codigo debe estar organizado por aplicaciones Django y documentado con archivos tecnicos.
7. Portabilidad: el proyecto debe incluir requirements.txt para instalar dependencias en otros entornos.

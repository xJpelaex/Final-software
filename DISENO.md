# DISENO DEL SISTEMA

## Modelo de Datos

Entidad principal: Reloj

| Campo | Tipo | Descripcion |
| --- | --- | --- |
| id | BigAutoField | Identificador unico generado por Django. |
| codigo | CharField | Codigo unico del reloj dentro del inventario. |
| nombre | CharField | Nombre comercial del reloj. |
| categoria | CharField | Categoria del reloj: Luxury, Sport, Classic, Smartwatch o Limited Edition. |
| precio | DecimalField | Precio del reloj con dos decimales. |
| descripcion | TextField | Descripcion detallada del producto. |
| fecha_creacion | DateTimeField | Fecha automatica de registro. |

## Arquitectura

```text
Usuario
  |
Django Views
  |
Models
  |
SQLite
```

## Componentes

Usuario: persona que interactua con el sistema desde el navegador. Puede consultar el catalogo o ingresar al panel administrativo si tiene credenciales.

Django Views: capa que recibe las solicitudes HTTP, consulta la informacion necesaria y retorna respuestas HTML. En este proyecto se implementa una vista de catalogo para consulta publica.

Models: capa de dominio y persistencia donde se define la entidad Reloj, sus campos, restricciones y comportamiento basico.

SQLite: base de datos local utilizada para almacenar usuarios, sesiones, registros administrativos y relojes del inventario.

## Panel Administrativo

El panel de Django Admin personalizado con Jazzmin permite registrar, editar, eliminar, buscar y filtrar relojes. La administracion del modelo Reloj incluye listado por codigo, nombre, categoria, precio y fecha de creacion.

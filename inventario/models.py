from django.db import models


class Reloj(models.Model):
    class Categoria(models.TextChoices):
        LUXURY = 'Luxury', 'Luxury'
        SPORT = 'Sport', 'Sport'
        CLASSIC = 'Classic', 'Classic'
        SMARTWATCH = 'Smartwatch', 'Smartwatch'
        LIMITED = 'Limited Edition', 'Limited Edition'

    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=120)
    categoria = models.CharField(max_length=30, choices=Categoria.choices)
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Reloj'
        verbose_name_plural = 'Relojes'
        ordering = ['nombre']

    def __str__(self):
        return f'{self.codigo} - {self.nombre}'

from django.contrib import admin

from .models import Reloj


@admin.register(Reloj)
class RelojAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'categoria', 'precio', 'fecha_creacion')
    search_fields = ('nombre',)
    list_filter = ('categoria',)
    ordering = ('nombre',)
    readonly_fields = ('fecha_creacion',)

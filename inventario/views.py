from django.db.models import Q
from django.shortcuts import render

from .models import Reloj


def catalogo(request):
    categoria = request.GET.get('categoria', '').strip()
    busqueda = request.GET.get('q', '').strip()
    relojes = Reloj.objects.all()

    if categoria:
        relojes = relojes.filter(categoria=categoria)

    if busqueda:
        relojes = relojes.filter(Q(nombre__icontains=busqueda))

    context = {
        'relojes': relojes,
        'categorias': Reloj.Categoria.choices,
        'categoria_actual': categoria,
        'busqueda': busqueda,
    }
    return render(request, 'inventario/catalogo.html', context)

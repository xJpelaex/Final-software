from decimal import Decimal

from django.core.management.base import BaseCommand

from inventario.models import Reloj


class Command(BaseCommand):
    help = 'Carga relojes de ejemplo para Luxury Time.'

    def handle(self, *args, **options):
        relojes = [
            {
                'codigo': 'LT-001',
                'nombre': 'Rolex Submariner',
                'categoria': Reloj.Categoria.LUXURY,
                'precio': Decimal('14500.00'),
                'descripcion': 'Reloj suizo de buceo con caja Oystersteel, bisel ceramico y calibre automatico de alta precision.',
            },
            {
                'codigo': 'LT-002',
                'nombre': 'Omega Speedmaster',
                'categoria': Reloj.Categoria.CLASSIC,
                'precio': Decimal('7800.00'),
                'descripcion': 'Cronografo iconico con historia aeroespacial, cristal de zafiro y movimiento Co-Axial Master Chronometer.',
            },
            {
                'codigo': 'LT-003',
                'nombre': 'Patek Philippe Nautilus',
                'categoria': Reloj.Categoria.LIMITED,
                'precio': Decimal('125000.00'),
                'descripcion': 'Pieza exclusiva de acero con diseno deportivo elegante, esfera azul y terminados artesanales de alta relojeria.',
            },
            {
                'codigo': 'LT-004',
                'nombre': 'Audemars Piguet Royal Oak',
                'categoria': Reloj.Categoria.LUXURY,
                'precio': Decimal('68000.00'),
                'descripcion': 'Reloj de lujo con caja octagonal, brazalete integrado y movimiento automatico visible por fondo transparente.',
            },
            {
                'codigo': 'LT-005',
                'nombre': 'Tag Heuer Carrera',
                'categoria': Reloj.Categoria.SPORT,
                'precio': Decimal('5200.00'),
                'descripcion': 'Cronografo deportivo inspirado en el automovilismo, con alta legibilidad y caja de acero inoxidable.',
            },
        ]

        for datos in relojes:
            Reloj.objects.update_or_create(codigo=datos['codigo'], defaults=datos)

        self.stdout.write(self.style.SUCCESS('Se cargaron 5 relojes de ejemplo.'))

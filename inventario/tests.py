from django.contrib.admin.sites import AdminSite
from django.test import TestCase
from django.urls import reverse

from .admin import RelojAdmin
from .models import Reloj


class RelojModelTests(TestCase):
    def test_str_incluye_codigo_y_nombre(self):
        reloj = Reloj.objects.create(
            codigo='LT-TST',
            nombre='Reloj de Prueba',
            categoria=Reloj.Categoria.CLASSIC,
            precio='1000.00',
            descripcion='Registro de prueba.',
        )

        self.assertEqual(str(reloj), 'LT-TST - Reloj de Prueba')


class RelojAdminTests(TestCase):
    def test_admin_configura_busqueda_filtros_y_listado(self):
        admin = RelojAdmin(Reloj, AdminSite())

        self.assertEqual(admin.list_display, ('codigo', 'nombre', 'categoria', 'precio', 'fecha_creacion'))
        self.assertEqual(admin.search_fields, ('nombre',))
        self.assertEqual(admin.list_filter, ('categoria',))


class CatalogoViewTests(TestCase):
    def setUp(self):
        Reloj.objects.create(
            codigo='LT-001',
            nombre='Rolex Submariner',
            categoria=Reloj.Categoria.LUXURY,
            precio='14500.00',
            descripcion='Reloj suizo de buceo.',
        )
        Reloj.objects.create(
            codigo='LT-002',
            nombre='Tag Heuer Carrera',
            categoria=Reloj.Categoria.SPORT,
            precio='5200.00',
            descripcion='Cronografo deportivo.',
        )

    def test_catalogo_busca_por_nombre(self):
        response = self.client.get(reverse('catalogo'), {'q': 'Rolex'})

        self.assertContains(response, 'Rolex Submariner')
        self.assertNotContains(response, 'Tag Heuer Carrera')

    def test_catalogo_filtra_por_categoria(self):
        response = self.client.get(reverse('catalogo'), {'categoria': Reloj.Categoria.SPORT})

        self.assertContains(response, 'Tag Heuer Carrera')
        self.assertNotContains(response, 'Rolex Submariner')

from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

from ..models import ConfiguracionClub


# Vistas que devuelven páginas HTML (templates). Las que devuelven JSON están en api.py.
# Solo entra personal del club (usuarios "staff"); si no, pide iniciar sesión
@staff_member_required
def home(request, pk=None):
    # La misma página muestra el listado (/) y la ficha de un socio (/socios/<id>/)
    configuracion = ConfiguracionClub.actual()
    return render(request, 'home.html', {
        'monto_cuota': configuracion.monto_cuota,
        'dia_vencimiento': configuracion.dia_vencimiento,
    })


# Ingresos de cada mes (/ingresos/); los datos los trae la API /api/pagos/ingresos/
@staff_member_required
def ingresos(request):
    return render(request, 'ingresos.html')

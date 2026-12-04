from django.contrib import admin

from .models import ConfiguracionClub, Socio, Pago

admin.site.site_header = "La Lonja Admin"
admin.site.site_title = "La Lonja Admin Portal"
admin.site.index_title = "Panel de control del club"


@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    list_display = ('apellido', 'nombre', 'dni', 'telefono', 'email', 'fecha_alta', 'activo')
    readonly_fields = ('fecha_reingreso',)
    search_fields = ('nombre', 'apellido', 'dni', 'telefono')
    list_filter = ('activo', 'fecha_alta')
    ordering = ('apellido', 'nombre')


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('socio', 'mes', 'anio', 'monto', 'fecha_pago')
    search_fields = ('socio__nombre', 'socio__apellido', 'socio__dni')
    list_filter = ('anio', 'mes', 'fecha_pago')
    ordering = ('-anio', '-mes')


@admin.register(ConfiguracionClub)
class ConfiguracionClubAdmin(admin.ModelAdmin):
    """Monto de la cuota y día de vencimiento. Es una sola fila: se edita, no se agrega ni se borra."""
    list_display = ('__str__', 'monto_cuota', 'dia_vencimiento')

    def has_add_permission(self, request):
        return not ConfiguracionClub.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

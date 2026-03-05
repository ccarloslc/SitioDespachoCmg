from django.contrib import admin
from .models import Diario, Municipio, Lugares, Equipo, EstadoAverias, GEE, OperacionesGEE

class DiarioAdmin(admin.ModelAdmin):
    list_display = ('id','usuario', 'observacion', 'fechatg')
    # list_display_links = ('observacion',)
    list_filter = ('fechatg',)
    # list_editable = ('observacion',)
    search_fields = ('fechatg',)
    list_per_page = 5

admin.site.register(Diario, DiarioAdmin)
admin.site.register(Municipio)
admin.site.register(Lugares)
admin.site.register(Equipo)
admin.site.register(EstadoAverias)
admin.site.register(GEE)
admin.site.register(OperacionesGEE)

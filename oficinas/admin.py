from django.contrib import admin

from .models import Categoria, Inscricao, Oficina, Participante

admin.site.register(Categoria)
admin.site.register(Oficina)
admin.site.register(Participante)
admin.site.register(Inscricao)

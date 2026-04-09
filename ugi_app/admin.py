from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Cita, Medico, Usuario

admin.site.register(Usuario, UserAdmin)
admin.site.register(Medico)
admin.site.register(Cita)
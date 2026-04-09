from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('clinica/', include('ugi_app.urls')), # Conectamos tu app aquí
]
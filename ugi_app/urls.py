from django.urls import path
from . import views

urlpatterns = [
    path('reservar/', views.lista_citas, name='lista_citas'),
    path('dashboard/', views.dashboard_citas, name='dashboard'),
]
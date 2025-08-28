from django.urls import path
from django.contrib.auth.decorators import login_required
from . import views

urlpatterns = [
    path('', views.Autenticacion.as_view(), name='autentica'),
    path('usuarios/crear/', views.crearUsuario.as_view(), name='crear_usuario')
]

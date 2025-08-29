from django.urls import path
from django.contrib.auth.views import LogoutView

from . import views
urlpatterns = [
    path('', views.Autenticacion.as_view(), name='autentica'),
    path('logout/', LogoutView.as_view(next_page='autentica'), name='logout'),
    path('inicio/', views.Inicio.as_view(), name='inicio')
]
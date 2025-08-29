from django.urls import path
from . import views 

urlpatterns = [
    path('productos/', views.listado_productos.as_view(), name='lista_prod'),
    path('productos/agregar', views.crear_producto.as_view(), name='agrega_prod'),
    path('productos/editar/<str:_id>', views.editar_producto.as_view(), name='edit_prod'),
    path('productos/eliminar/<str:_id>', views.eliminar_producto, name='del_prod'),
]
from django.shortcuts import redirect, get_object_or_404
from .models import Producto
from .form import ProductoForm
from django.views.generic import ListView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy
from bson import ObjectId


class listado_productos(ListView):
    model = Producto
    template_name = 'productos/index.html'
    context_object_name = 'productos'
    queryset = Producto.objects.all()

class crear_producto(CreateView):
    model = Producto
    template_name = 'productos/crear.html'
    form_class = ProductoForm
    success_url = reverse_lazy('lista_prod')


class editar_producto(UpdateView):
    model = Producto
    template_name = 'productos/editar.html'
    form_class = ProductoForm
    success_url = reverse_lazy('lista_prod')
    pk_url_kwarg = '_id'

    def get_object(self, queryset = None):
        _id = self.kwargs.get(self.pk_url_kwarg)
        return get_object_or_404(Producto, _id=ObjectId(_id))

def eliminar_producto(request, _id):
    deleted, _ = Producto.objects.filter(_id=ObjectId(_id)).delete()
    if deleted == 0:
        print("no se pudo eliminar")
    else:
        print("se elimino el registro")
    return redirect('lista_prod')
from django.shortcuts import render
from django.views.generic import ListView, UpdateView, CreateView, DeleteView
from .models import Usuarios
from .form import UsuariosForm, LoginForm
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.views.generic import FormView
from django.contrib import messages

class Autenticacion(FormView):
    template_name = 'usuarios/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)  # ahora funciona sin error
        print(f"Usuario válido: {user.username}")
        return super().form_valid(form)

    def form_invalid(self, form):
        # opcional: no mostrar ningún mensaje
        return super().form_invalid(form)


class crearUsuario(CreateView):
    model = Usuarios
    template_name = 'usuarios/crear.html'
    form_class = UsuariosForm

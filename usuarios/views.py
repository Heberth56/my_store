from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView
from .form import LoginForm


class SessionRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if 'user_id' not in request.session:
            return redirect('/')
        return super().dispatch(request, *args, **kwargs)

class Autenticacion(FormView):
    template_name = 'usuarios/login.html'
    form_class = LoginForm
    success_url = reverse_lazy('inicio')


    def form_valid(self, form):
        user = form.get_user()
        self.request.session['user_id'] = str(user.pk)
        return super().form_valid(form)
    
    def form_invalid(self, form):
        print("credenciales incorrectas")
        return super().form_invalid(form)

class Inicio(SessionRequiredMixin, TemplateView):
    template_name = 'pages/inicio.html'
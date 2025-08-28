from django import forms
from .models import Usuarios
from django.contrib.auth.forms import AuthenticationForm

# Esta funcion crea el formulario de inicio de session


class LoginForm(AuthenticationForm):
    
    username = forms.CharField(
        label="Nombre de usuario",
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese su nombre de usuario'
            }
        )
    )
    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese su contraseña'
            }
        )
    )

    def non_field_errors(self):
        """Sobrescribe los errores no asociados a un campo para que no aparezcan."""
        return self.error_class([])


class UsuariosForm(forms.ModelForm):
    class Meta:
        model = Usuarios
        fields = ['username', 'nombres', 'cedula', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ingrese su nombre de usuario'}),
            'nombres': forms.TextInput(attrs={'class': 'form-control'}),
            'cedula': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.TextInput(attrs={'class': 'form-control'})
        }

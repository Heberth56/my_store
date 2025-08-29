from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):

    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'disponible']

    nombre = forms.CharField(
        label="Nombre del producto",
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Ingrese el nombre del producto'
            }
        )
    )

    descripcion = forms.CharField(
        label="Descripción",
        widget=forms.Textarea(
            attrs={
                'class':'form-control',
                'placeholder':'Ingrese la descripción'
            }
        )
    )

    precio = forms.DecimalField(
        label="Precio",
        widget=forms.NumberInput(
            attrs={
                'class':'form-control',
                'placeholder':'Ingrese el precio'
            }
        )
    )

    stock = forms.IntegerField(
        label="Stock",
        widget=forms.NumberInput(
            attrs={
                'class':'form-control',
                'placeholder':'Ingrese el stock'
            }
        )
    )

    disponible = forms.BooleanField(
        label="Disponible",
        widget=forms.CheckboxInput(
            attrs={
                'class':'form-check-input',
            }
        )
    )
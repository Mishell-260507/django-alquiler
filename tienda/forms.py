from django import forms
from django.utils import timezone
from .models import Alquiler, Pelicula

class AlquilerForm(forms.ModelForm):
    class Meta:
        model = Alquiler
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pelicula'].queryset = Pelicula.objects.filter(disponible=True)

    # VALIDACIÓN BACKEND
    def clean(self):
        cleaned_data = super().clean()
        cliente = cleaned_data.get('cliente')
        pelicula = cleaned_data.get('pelicula')
        fecha = cleaned_data.get('fecha_alquiler')

        if cliente and pelicula and fecha:
            existe = Alquiler.objects.filter(
                cliente=cliente,
                pelicula=pelicula,
                fecha_alquiler__date=fecha
            ).exists()

            if existe:
                raise forms.ValidationError(
                    "⚠️ Este cliente ya alquiló esta película en esta fecha."
                )

        return cleaned_data

class SimulacionForm(forms.Form):
    cantidad = forms.IntegerField(label="Cantidad de ventas", min_value=1)
    precio_min = forms.FloatField(label="Precio mínimo")
    precio_max = forms.FloatField(label="Precio máximo")

    def clean(self):
        cleaned_data = super().clean()
        min_p = cleaned_data.get('precio_min')
        max_p = cleaned_data.get('precio_max')

        if min_p and max_p and min_p > max_p:
            raise forms.ValidationError("El precio mínimo no puede ser mayor al máximo")

        return cleaned_data



        
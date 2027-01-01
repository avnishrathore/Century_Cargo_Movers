from django import forms

from .models import TransportRequest


class CustomerCargoRequestForm(forms.ModelForm):
    class Meta:
        model = TransportRequest
        fields = ('transport_mode', 'pickup_location', 'delivery_location', 'cargo_description', 'requested_date')
        widgets = {
            'transport_mode': forms.RadioSelect,
            'pickup_location': forms.TextInput(attrs={'placeholder': 'City, airport, warehouse or address'}),
            'delivery_location': forms.TextInput(attrs={'placeholder': 'City, airport, warehouse or address'}),
            'cargo_description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe cargo, weight, dimensions and special handling needs'}),
            'requested_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != 'transport_mode':
                field.widget.attrs['class'] = 'form-control'

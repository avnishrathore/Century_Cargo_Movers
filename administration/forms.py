from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from bookings.models import Booking
from customers.models import Customer
from quotations.models import Quotation
from shipments.models import Shipment
from transport_requests.models import TransportRequest


class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'


class AdminLoginForm(BootstrapFormMixin, AuthenticationForm):
    pass


class CustomerForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'


class TransportRequestForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = TransportRequest
        fields = '__all__'
        widgets = {'requested_date': forms.DateInput(attrs={'type': 'date'})}


class QuotationForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Quotation
        fields = '__all__'
        widgets = {'valid_until': forms.DateInput(attrs={'type': 'date'})}


class BookingForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'
        widgets = {'booking_date': forms.DateInput(attrs={'type': 'date'})}


class ShipmentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Shipment
        fields = '__all__'
        widgets = {
            'estimated_delivery': forms.DateInput(attrs={'type': 'date'}),
            'actual_delivery': forms.DateInput(attrs={'type': 'date'}),
        }


class StaffForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.is_staff = True
        if commit:
            user.save()
        return user

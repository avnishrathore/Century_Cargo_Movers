from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render
from django.utils import timezone
from uuid import uuid4

from bookings.models import Booking
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required

from customers.models import Customer

from .forms import CustomerLoginForm, CustomerRegistrationForm
from transport_requests.forms import CustomerCargoRequestForm


def index(request):
    return render(request, 'core/module_placeholder.html', {'module_name': 'Accounts'})


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = CustomerRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        Customer.objects.create(
            user=user, name=form.cleaned_data['name'], email=user.email,
            phone=form.cleaned_data['phone'], company_name=form.cleaned_data['company_name'],
        )
        login(request, user)
        messages.success(request, 'Your customer account has been created successfully.')
        return redirect('home')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = CustomerLoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.POST.get('next') or 'home')
    return render(request, 'login.html', {'form': form})


@require_POST
@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been signed out.')
    return redirect('home')


@login_required
def book_cargo(request):
    customer, _ = Customer.objects.get_or_create(
        user=request.user,
        defaults={
            'name': request.user.get_full_name() or request.user.username,
            'email': request.user.email or f'{request.user.username}@example.com',
            'phone': '',
        },
    )
    form = CustomerCargoRequestForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            cargo_request = form.save(commit=False)
            cargo_request.customer = customer
            cargo_request.save()
            booking = Booking.objects.create(
                reference=f'CCM-{timezone.localdate():%Y%m%d}-{uuid4().hex[:6].upper()}',
                customer=customer,
                booking_date=cargo_request.requested_date,
                status=Booking.Status.CONFIRMED,
            )
        messages.success(request, f'Your {cargo_request.get_transport_mode_display()} booking is confirmed. Booking reference: {booking.reference}. Our team will contact you with shipment updates.')
        return redirect('book-cargo')
    return render(request, 'accounts/book_cargo.html', {'form': form})

# Create your views here.

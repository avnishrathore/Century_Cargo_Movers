from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from bookings.models import Booking
from customers.models import Customer
from quotations.models import Quotation
from shipments.models import Shipment
from transport_requests.models import TransportRequest

from .forms import (AdminLoginForm, BookingForm, CustomerForm, QuotationForm,
                    ShipmentForm, StaffForm, TransportRequestForm)


staff_required = user_passes_test(lambda user: user.is_authenticated and user.is_staff, login_url='administration:login')

RESOURCES = {
    'customers': (Customer, CustomerForm, ['name', 'email', 'phone', 'company_name', 'is_active']),
    'transport-requests': (TransportRequest, TransportRequestForm, ['id', 'customer', 'pickup_location', 'delivery_location', 'requested_date', 'status']),
    'quotations': (Quotation, QuotationForm, ['id', 'transport_request', 'amount', 'valid_until', 'status']),
    'bookings': (Booking, BookingForm, ['reference', 'customer', 'booking_date', 'status']),
    'shipments': (Shipment, ShipmentForm, ['tracking_number', 'booking', 'origin', 'destination', 'status', 'updated_at']),
}


def login_view(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('administration:dashboard')
    form = AdminLoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        if user.is_staff:
            login(request, user)
            return redirect(request.POST.get('next') or 'administration:dashboard')
        form.add_error(None, 'This account is not authorized for the admin panel.')
    return render(request, 'administration/login.html', {'form': form})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('administration:login')


@staff_required
def dashboard(request):
    shipments_by_status = {status: Shipment.objects.filter(status=value).count() for value, status in Shipment.Status.choices}
    revenue = Quotation.objects.filter(status=Quotation.Status.ACCEPTED).aggregate(total=Sum('amount'))['total'] or Decimal('0')
    context = {
        'customer_count': Customer.objects.count(), 'booking_count': Booking.objects.count(),
        'shipment_count': Shipment.objects.count(), 'request_count': TransportRequest.objects.count(),
        'pending_quotations': Quotation.objects.filter(status=Quotation.Status.PENDING).count(),
        'revenue': revenue, 'recent_shipments': Shipment.objects.select_related('booking__customer')[:6],
        'chart_labels': list(shipments_by_status.keys()), 'chart_values': list(shipments_by_status.values()),
    }
    return render(request, 'administration/dashboard.html', context)


def resource_config(resource):
    if resource not in RESOURCES:
        raise ValueError('Unknown resource')
    return RESOURCES[resource]


@staff_required
def resource_list(request, resource):
    try:
        model, _, columns = resource_config(resource)
    except ValueError:
        return redirect('administration:dashboard')
    query = request.GET.get('q', '').strip()
    objects = model.objects.all()
    if query:
        objects = objects.filter(Q(pk__icontains=query) | Q(**{f'{model._meta.pk.name}__icontains': query}))
        # Model-specific text searches keep lookup behavior predictable.
        if model is Customer:
            objects = model.objects.filter(Q(name__icontains=query) | Q(email__icontains=query) | Q(company_name__icontains=query))
        elif model is Booking:
            objects = model.objects.filter(Q(reference__icontains=query) | Q(customer__name__icontains=query))
        elif model is Shipment:
            objects = model.objects.filter(Q(tracking_number__icontains=query) | Q(origin__icontains=query) | Q(destination__icontains=query))
    page = Paginator(objects, 10).get_page(request.GET.get('page'))
    return render(request, 'administration/resource_list.html', {'resource': resource, 'objects': page, 'columns': columns, 'query': query})


@staff_required
def resource_create(request, resource):
    try:
        _, form_class, _ = resource_config(resource)
    except ValueError:
        return redirect('administration:dashboard')
    form = form_class(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save(); messages.success(request, 'Record created successfully.')
        return redirect('administration:resource-list', resource=resource)
    return render(request, 'administration/resource_form.html', {'form': form, 'resource': resource, 'action': 'Create'})


@staff_required
def resource_edit(request, resource, pk):
    try:
        model, form_class, _ = resource_config(resource)
    except ValueError:
        return redirect('administration:dashboard')
    form = form_class(request.POST or None, instance=get_object_or_404(model, pk=pk))
    if request.method == 'POST' and form.is_valid():
        form.save(); messages.success(request, 'Record updated successfully.')
        return redirect('administration:resource-list', resource=resource)
    return render(request, 'administration/resource_form.html', {'form': form, 'resource': resource, 'action': 'Edit'})


@staff_required
def resource_delete(request, resource, pk):
    try:
        model, _, _ = resource_config(resource)
    except ValueError:
        return redirect('administration:dashboard')
    obj = get_object_or_404(model, pk=pk)
    if request.method == 'POST':
        obj.delete(); messages.success(request, 'Record deleted successfully.')
        return redirect('administration:resource-list', resource=resource)
    return render(request, 'administration/confirm_delete.html', {'object': obj, 'resource': resource})


@staff_required
def staff_list(request):
    return render(request, 'administration/staff_list.html', {'staff': User.objects.filter(is_staff=True).order_by('username')})


@staff_required
def staff_create(request):
    form = StaffForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save(); messages.success(request, 'Staff user created successfully.')
        return redirect('administration:staff-list')
    return render(request, 'administration/resource_form.html', {'form': form, 'resource': 'staff', 'action': 'Create staff user'})


@staff_required
def reports(request):
    return render(request, 'administration/reports.html', {
        'statuses': [(label, Shipment.objects.filter(status=value).count()) for value, label in Shipment.Status.choices],
        'accepted_revenue': Quotation.objects.filter(status=Quotation.Status.ACCEPTED).aggregate(total=Sum('amount'))['total'] or Decimal('0'),
        'delivered': Shipment.objects.filter(status=Shipment.Status.DELIVERED).count(),
    })


index = dashboard

# Create your views here.

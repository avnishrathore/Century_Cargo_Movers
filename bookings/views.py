from django.shortcuts import render


def index(request):
    return render(request, 'core/module_placeholder.html', {'module_name': 'Bookings'})

# Create your views here.

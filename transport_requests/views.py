from django.shortcuts import render


def index(request):
    return render(request, 'core/module_placeholder.html', {'module_name': 'Transport Requests'})

# Create your views here.

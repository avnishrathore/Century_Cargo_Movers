from django.contrib import messages
from django.shortcuts import redirect, render
from accounts.views import book_cargo, login_view as login, logout_view, register

from .forms import ContactMessageForm


def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def service(request):
    return render(request, 'service.html')


def service_areas(request):
    return render(request, 'service_areas.html')


def contact(request):
    if request.method == 'POST':
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')
    else:
        form = ContactMessageForm()

    return render(request, 'contact.html', {'form': form})


def quote(request):
    return render(request, 'quote.html')


def track(request):
    return render(request, 'track.html')


def pricing(request):
    return render(request, 'price.html')


def feature(request):
    return render(request, 'feature.html')


def team(request):
    return render(request, 'team.html')


def testimonial(request):
    return render(request, 'testimonial.html')


def not_found(request):
    return render(request, '404.html', status=404)

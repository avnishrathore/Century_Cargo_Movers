from django.shortcuts import render


def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def service(request):
    return render(request, 'service.html')


def contact(request):
    return render(request, 'contact.html')


def quote(request):
    return render(request, 'quote.html')


def track(request):
    return render(request, 'track.html')


def login(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')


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

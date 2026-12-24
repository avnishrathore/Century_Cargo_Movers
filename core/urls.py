from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.service, name='service'),
    path('contact/', views.contact, name='contact'),
    path('quote/', views.quote, name='quote'),
    path('track/', views.track, name='track'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('pricing/', views.pricing, name='pricing'),
    path('features/', views.feature, name='feature'),
    path('team/', views.team, name='team'),
    path('testimonials/', views.testimonial, name='testimonial'),
    path('404/', views.not_found, name='not_found'),
]

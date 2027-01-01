from django.urls import path

from . import views

app_name = 'administration'
urlpatterns = [path('', views.index, name='index')]
urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.dashboard, name='dashboard'),
    path('', views.dashboard, name='index'),
    path('reports/', views.reports, name='reports'),
    path('staff/', views.staff_list, name='staff-list'),
    path('staff/create/', views.staff_create, name='staff-create'),
    path('<str:resource>/', views.resource_list, name='resource-list'),
    path('<str:resource>/create/', views.resource_create, name='resource-create'),
    path('<str:resource>/<int:pk>/edit/', views.resource_edit, name='resource-edit'),
    path('<str:resource>/<int:pk>/delete/', views.resource_delete, name='resource-delete'),
]

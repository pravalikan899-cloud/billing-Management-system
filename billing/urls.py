from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('clients/', views.clients, name='clients'),
    path('invoices/', views.invoices, name='invoices'),
    path('contact/', views.contact, name='contact'),
]

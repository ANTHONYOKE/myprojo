
from django.urls import path

from nyapp import views
from nyapp.views import home

urlpatterns=[

path('',home,name='home'),

path('aboutus/', views.about, name='aboutus'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('gallery/', views.gallery, name='gallery'),



]
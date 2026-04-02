from django.urls import path
from . import views


urlpatterns = [
    path('thank-you', views.thank_you, name='thank_you'),
    path('', views.index, name='home'),
    path('about-us', views.about, name='about'),
    path('menu', views.menu, name='menu'),
    path('booking', views.booking, name='booking'),
    path('gallery', views.gallery, name='gallery'),
]
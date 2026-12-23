from django.urls import path
from . import views

urlpatterns = [
    path('about-app/', views.about_app, name='about_app'),
    path('', views.home, name='home'),
    path('artworks/', views.artworks, name='artworks'),
    path('techniques/', views.techniques, name='techniques'),
]
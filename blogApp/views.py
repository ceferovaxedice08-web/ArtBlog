from django.shortcuts import render
from django.http import HttpResponse

def about_app(request):
    return HttpResponse("Art blog is ready")

def home(request):
    return render(request, 'blogApp/home.html')

def artworks(request):
    return render(request, 'blogApp/artworks.html')

def techniques(request):
    return render(request, 'blogApp/techniques.html')
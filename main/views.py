from django.shortcuts import render
from .models import Plat
from django.conf import settings
def home(request):
    return render(request, 'index.html', {
        'restaurant_name': settings.RESTAURANT_NAME
    })
def menu(request):
    plats = Plat.objects.all()
    return render(request, 'menu.html', {'plats': plats})
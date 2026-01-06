import csv

from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.urls import reverse
from pagination import settings


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    with open(f'{settings.BUS_STATION_CSV}', encoding='utf-8') as csvfile:
        bus_stations_list = list(csv.DictReader(csvfile))
    paginator = Paginator(bus_stations_list, 10)
    page = paginator.get_page(request.GET.get('page'))
    context = {
        'bus_stations': page.object_list,
        'page': page,
    }
    return render(request, 'stations/index.html', context)

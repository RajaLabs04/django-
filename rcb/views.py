from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def cap(request):
    return HttpResponse('<h1>Virat Kohli</h1>')
def vicecap(request):
    return HttpResponse('<h1>Faf Du Plesis</h1>')
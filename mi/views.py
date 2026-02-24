from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def cap(request):
    return HttpResponse('<h1>Rohit Sharma</h1>')
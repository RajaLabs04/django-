from django.urls import path
from mi.views import *
app_name='kajal'
urlpatterns = [
    path('cap/',cap,name='cap')
]

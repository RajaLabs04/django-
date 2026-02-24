from django.urls import path
from csk.views import *
app_name='kajal'
urlpatterns = [
    path('cap/',cap,name='cap')
]

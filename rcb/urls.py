from django.urls import path
from rcb.views import *
app_name='sayar'
urlpatterns = [
    path('cap/',cap,name='cap'),
    path('vicecap',vicecap,name='vicecap'),
]

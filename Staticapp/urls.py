from django.urls import path
from Templateapp.views import display

urlpatterns = [
    path('', display, name='display'),
]

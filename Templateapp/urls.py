from django.contrib import admin
from django.urls import path


# from Templateapp.view import portfolio
from Templateapp.views import portfolio,greet,Seath





urlpatterns = [
    path('portfolio/',portfolio,name='portfolio'),
    path('greet/',greet,name='greet'),
    path('Seath/',Seath,name='Seath'),

    
]
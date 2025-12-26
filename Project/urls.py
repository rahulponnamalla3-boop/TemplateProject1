from django.contrib import admin
from django.urls import path

from Project.views import Bigbash


urlpatterns = [
   
    path('Bigbash/',Bigbash,name='Bigbash')
    
]
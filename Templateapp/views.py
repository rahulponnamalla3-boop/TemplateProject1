from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.



def portfolio(request):

    data = {
        'name': 'Rahul',
        'age': 23,
        'coaching':'Python'
    }
    
    return render(request,'index.html', context=data)


def greet(request):
    return HttpResponse("Hello Rolando")

def Seath(request):
    return render(request,'index.html')
    
   
    
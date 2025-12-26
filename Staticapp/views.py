from django.http import HttpResponse

def display(request):
    return HttpResponse("Hello Rahul, Django is working!")

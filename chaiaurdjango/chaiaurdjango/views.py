from django.http import HttpResponse
from django.shortcuts import render  #to render the htmlpages

def home(request):
    return render(request, 'website/index.html')


def about(request):
    return HttpResponse("This is the about page.")
def contact(request):
    return HttpResponse("This is the contact page.")
def services(request):
    return HttpResponse("These are our services.")
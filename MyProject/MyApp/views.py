from urllib import request

from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(requuest):
    return render(request,"hello/index.html")
def Hadi(request):
    return HttpResponse("Hello to me(Haid*)")
def devid(request):
    return HttpResponse("<h1>hello devid</h1>")
def great(request,name):
    return HttpResponse(f"Hello, {name.capitalize()}!")
def greet(request,user):
    return render(request,"hello/greet.html",
                  {
                      "user":user.capitalize()
                  })

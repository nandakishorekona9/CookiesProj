from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def setcookie(request):
    response=HttpResponse("Cookie Created")
    response.set_cookie('ID','24501A1263')
    return response

def getcookie(request):
    i=request.COOKIES.get('ID')
    return HttpResponse("Cookie Value is "+str(i))

def delcookie(request):
    response=HttpResponse("Cookie Deleted")
    response.delete_cookie('ID')
    return response

def display(request):
    return render(request,'home.html')
from django.shortcuts import render , HttpResponse
from my_app.models import Contact

def index(request):
     return render(request,"base.html")
def products(request):
     return  HttpResponse("products")

def contact(request):
     if request.method == "POST":
          name = request.POST.get("name")
          email = request.POST.get("email")
          message = request.POST.get("message")
          contact= Contact(name=name,email=email,message=message)


          contact.save()
     return  render(request,"contact.html")

def image(request):
     return  HttpResponse("image")          

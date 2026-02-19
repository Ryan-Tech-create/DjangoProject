from django.shortcuts import render

from .models import Contact

# Create your views here.
def index(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about us.html')

def services(request):
    return render(request,'services.html')
def contact(request):
    if request.method == 'POST':
        fullname = request.POST.get("fullname")
        email = request.POST["email"]
        message = request.POST["message"]
            #save to database
        Contact.objects.create(
            FullName=fullname,
            Email=email,
            Message=message
        )

        return render(request, 'index.html')

    return render(request,'Contact Us.html')

def skills(request):
    return render(request, 'myapp/skills.html')

def tools(request):
    return render(request, 'myapp/tools.html')

def growth(request):
    return render(request, 'myapp/growth.html')

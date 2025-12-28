from django.shortcuts import render

# Create your views here.
def HomePage(request):
    return render(request,"index.html")

def AboutPage(request):
    return render(request,"about.html")
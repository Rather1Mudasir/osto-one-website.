from django.shortcuts import render,HttpResponse

def index(request):
    return render(request,'index.html')
# main/views.py

# Create your views here.

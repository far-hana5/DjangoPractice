from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def Deep_learning(request):
    return render(request,'DL.html')


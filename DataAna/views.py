from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def dataanalysis(request):
    return HttpResponse('<h1> This part is from data analysis  function and DataAna app</h1>')

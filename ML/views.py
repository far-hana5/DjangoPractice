from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def machine_learning(request):
    return render(request,'ML.html')


def KNN(request):
    return render(request,'KNN.html')

def SVM(request):
    return render(request,'SVM.html')
#def machine_learning(request):
#    return HttpResponse('<h1> This part is from machine learning function and ML app</h1>')
#
#def Regression(request):
#    return HttpResponse('<h1> This part is from regression function and ML app</h1>')

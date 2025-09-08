

from django.urls import path
#from ML import views as ml
#from ML.views import machine_learning #by using function name
#from ML.views import Regression
from .import views
urlpatterns = [
    
    path('mac/',views.machine_learning),
    path('knn/',views.KNN),
    path('svm/',views.SVM),
    
   
]

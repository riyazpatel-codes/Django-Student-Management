from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.index, name='home'),
    path('insert/', views.insert, name='insert'),
    path('insertStudent/', views.insertData, name='insertStudent'),
    path('displayStudent/', views.displayData, name='displayStudent'),
    path('updateStudent/<int:id>/', views.updateStudent, name='updateStudent'),
    path('deleteStudent/<int:id>/', views.deleteStudent, name='deleteStudent'),
]

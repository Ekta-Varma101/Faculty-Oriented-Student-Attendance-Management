from django.urls import path
from .import views

urlpatterns=[
    path('',views.home),
    path('addstudent/',views.addstudent,name="addstudent"),
    path('allstudent/',views.allstudent,name="allstudent"),
    path('updatestudent/<str:id>',views.updatestudent,name="updatestudent"),
    path('deletestudent/<str:id>',views.deletestudent,name="deletestudent"),
]
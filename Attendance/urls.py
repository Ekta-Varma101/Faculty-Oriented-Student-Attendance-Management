from django.urls import path
from .import views

urlpatterns=[
    path('',views.home),
    path('allattendance/',views.allattendance,name="allattendance"),
    path('addattendance/',views.addattendance,name="addattendance"),
    path('updateattendance/',views.updateattendance,name="updateattendance"),
    path('deleteattendance/<int:id>',views.deleteattendance,name="deleteattendance"),
]
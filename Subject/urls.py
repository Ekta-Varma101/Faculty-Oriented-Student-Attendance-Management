from django.urls import path
from .import views

urlpatterns=[
    path('',views.home),
    path('allsubjects/',views.allsubjects,name="allsubjects"),
    path('addsubject/',views.addsubject,name="addsubject"),
    path('updatesubject/<int:id>',views.updatesubject,name="updatesubject"),
    path('deletesubject/<int:id>',views.deletesubject,name="deletesubject"),
]
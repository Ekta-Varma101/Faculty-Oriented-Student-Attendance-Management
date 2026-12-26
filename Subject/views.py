from django.shortcuts import render,redirect
from .models import Subjects
from .addsubject import AddSubjects,UpdateSubjects

# Create your views here.
def home(request):
    return render(request,"subjects/home.html")

def allsubjects(request):
    data=Subjects.objects.all()
    context={
        "data":data
    }
    return render(request,"subjects/allsubjects.html",context)

def addsubject(request):
    if(request.method=="POST"):
        myform=AddSubjects(request.POST)
        context={
            "myform":myform
        }

        if(myform.is_valid()):
            myform.save()
            return redirect("allsubjects")
    else:
        myform=AddSubjects
        context={
            "myform":myform
        }
    return render(request,"subjects/addsubjects.html",context)

def updatesubject(request,id):
    data=Subjects.objects.get(id=id)
    if(request.method=="POST"):
        myform=UpdateSubjects(request.POST,instance=data)
        context={
                    "myform":myform
                }

        if(myform.is_valid()):
            myform.save()
            return redirect("allsubjects")
    else:
        myform=UpdateSubjects(instance=data)
        context={
            "myform":myform
        }
    return render(request,"subjects/updatesubject.html",context)

def deletesubject(request,id):
    data=Subjects.objects.get(id=id)
    data.delete()
    return redirect("allsubjects")




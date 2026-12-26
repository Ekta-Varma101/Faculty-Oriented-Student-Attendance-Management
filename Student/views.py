from django.shortcuts import render,redirect
from .models import Students
from .addstudent import AddStudent,UpdateStudent


# Create your views here.
def home(request):
    return render(request,"students/home.html")

def allstudent(request):
    data=Students.objects.all()
    context={
        "data":data
    }
    return render(request,"students/allstudent.html",context)

def addstudent(request):
    if(request.method=="POST"):
        myform=AddStudent(request.POST)
        context={
            "myform":myform
        }

        if(myform.is_valid()):
            myform.save()
            return redirect("allstudent")
    else:
        myform=AddStudent
        context={
            "myform":myform
        }
    return render(request,"students/addstudent.html",context)

def updatestudent(request,id):
    data=Students.objects.get(enroll_no=id)
    if(request.method=="POST"):
        myform=UpdateStudent(request.POST,instance=data)
        context={
                "myform":myform
            }

        if(myform.is_valid()):
            myform.save()
            return redirect("allstudent")
    else:
        myform=UpdateStudent(instance=data)
        context={
            "myform":myform
        }
    return render(request,"students/updatestudent.html",context)

def deletestudent(request,id):
    data=Students.objects.get(enroll_no=id)
    data.delete()
    return redirect("allstudent")



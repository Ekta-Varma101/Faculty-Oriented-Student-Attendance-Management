from django.shortcuts import render,redirect
from Attendance.models import Attendance
from Student.models import  Students
from Subject.models import Subjects

def dashboard(request):
    total_student=Students.objects.all().count()
    total_subject=Subjects.objects.all().count()
    total_attendance=Attendance.objects.all().count()
    context={
        "total_students":total_student,
        "total_subjects":total_student,
        "total_attendance":total_student,
    }
    return render(request,"dashboard.html",context)

def calculateattendance(request):
    stu_data=Students.objects.all()
    att_data=Attendance.objects.all()
    result=[]
    for i in stu_data:
        sub=Attendance.objects.filter(student=i)       
        for j in sub.values('subject').distinct():
            data=Attendance.objects.filter(student=i,subject=j['subject'])
            total=data.count()
            present=data.filter(status='Present').count()
            if(total>0):
                per=present/total*100
            else:
                per=0
            print(total)
            print(present)
            print(per)
            
            result.append(
                {
                    'student':i,
                    'course':i.course,
                    'sem':i.sem,
                    'subject':data.first().subject.subject if data.first().subject else 'No Subject',
                    'total':total,
                    'present':present,
                    'per':round(per,2)
                }
                )
    return render(request,"calculateattendance.html",{"result":result})
    



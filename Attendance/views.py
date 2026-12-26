from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from .models import Students, Subjects, Attendance
from .addattendance import AddAttendance


def addattendance(request):
    subject_id = (
        request.POST.get('subject')
        or request.GET.get('subject')
    )

    subject = Subjects.objects.get(id=subject_id)

    students = Students.objects.filter(
        course=subject.course,
        sem=subject.sem
    )

    if request.method == 'POST':
        myform = AddAttendance(request.POST)

        if myform.is_valid():
            attendance_date = myform.cleaned_data['date']

            records = []
            errors = []

            for student in students:
                status = request.POST.get(
                    f'status_{student.enroll_no}'
                )

                if status not in ['Present', 'Absent']:
                    errors.append(student.enroll_no)
                    continue

                records.append(
                    Attendance(
                        student=student,
                        subject=subject,
                        date=attendance_date,
                        status=status
                    )
                )

            if errors:
                messages.error(
                    request,
                    'Har student ka Present ya Absent select karo.'
                )
            else:
                try:
                    with transaction.atomic():
                        for record in records:
                            if Attendance.objects.filter(
                                    student=record.student,
                                    subject=record.subject,
                                    date=record.date
                                ).exists():
                                raise ValueError("Duplicate")
                        Attendance.objects.bulk_create(records)
                    messages.success(
                        request,
                        'Attendance Saved.'
                    )
                    return redirect('allattendance')

                except Exception:
                    messages.error(
                        request,
                        'Attendance with this course sem ans subject and date are already mark'
                    )
            
    else:
        myform = AddAttendance()

    return render(
        request,
        'attendance/addattendance.html',
        {
            'students': students,
            'subject': subject,
            'myform': myform
        }
    )


# Create your views here.
def home(request):
    return render(request,"attendance/home.html")

def allattendance(request):
    subject=Subjects.objects.all()
    context={
        "subjects":subject
    }
    return render(request,"attendance/allattendance.html",context)

# def addattendance(request):
#     subject_id=request.POST.get("subject")
#     subject=Subjects.objects.get(id=subject_id)
#     course=subject.course
#     sem=subject.sem
#     students=Students.objects.filter(course=course,sem=sem).order_by('id')
#     if(request.method=="POST"):
#         myform=AddAttendance(request.POST)
#         context={
#             "myform":myform
#         }

#         if(myform.is_valid()):
#             myform.save()
#             return redirect("allattendance")
#     else:
#         myform=AddAttendance
#         context={
#             'students':students,
#             'subject':subject,
#             "myform":myform
#         }
#     return render(request,"attendance/addattendance.html",context)

def updateattendance(request):
    subject_id = request.GET.get('subject') or request.POST.get('subject')
    selected_date = request.GET.get('date') or request.POST.get('date', '')

    subject = Subjects.objects.get(id=subject_id)

    students = Students.objects.filter(
        course=subject.course,
        sem=subject.sem
    )

    attendance_records = {}

    if selected_date:
        records = Attendance.objects.filter(
            subject=subject,
            date=selected_date
        )

        for record in records:
            if record.student_id:
                attendance_records[record.student_id] = record.status

    if request.method == 'POST' and selected_date:
        for student in students:
            status = request.POST.get(f'status_{student.enroll_no}')

            if status in ['Present', 'Absent']:
                Attendance.objects.update_or_create(
                    student=student,
                    subject=subject,
                    date=selected_date,
                    defaults={'status': status}
                )

        return redirect(
            "allattendance"
        )

    for student in students:
        student.saved_status = attendance_records.get(student.enroll_no, '')

    return render(request, 'attendance/updateattendance.html', {
        'subject': subject,
        'students': students,
        'selected_date': selected_date,
    })

def deleteattendance(request,id):
    data=Attendance.objects.get(id=id)
    data.delete()
    return redirect("allattendance")





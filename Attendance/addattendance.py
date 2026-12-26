from django import forms
from .models import Attendance

class AddAttendance(forms.ModelForm):
    class Meta:
        model=Attendance
        fields=['date']


        widgets={
            'date':forms.DateInput(
                attrs={
                    'type':'date'
                }
            )
        }

    def clean(self):
        cleaned_data=super().clean()
        student=cleaned_data.get('student')
        subject=cleaned_data.get('subject')
        date=cleaned_data.get('date')
        data=Attendance.objects.all()
        cout=0
        for i in data:
            if(i.subject==subject and i.student==student and i.date==date):
                cout=1
        if(cout==1):
            raise forms.ValidationError(
                "Already Marks attendance"
            )
        return cleaned_data


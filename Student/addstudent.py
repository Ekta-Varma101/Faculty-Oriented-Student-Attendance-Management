from django import forms
from .models import Students

class AddStudent(forms.ModelForm):
    class Meta:
        model=Students
        fields="__all__"

    
    name=forms.CharField(
        label="Student Name",
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder':'Enter Student Name',
            }
        ))
    enroll_no=forms.CharField(
        label="Enrollment No",
        widget=forms.TextInput(
            attrs={
               'placeholder':'Enter Enrollment No' 
            }
        ))
    sem=forms.CharField(label="Semester")
            
    course=forms.ChoiceField(
        choices=[
            ('Msc.IT','Msc.IT'),
            ('B.C.A','B.C.A'),
            ('B.com','B.com'),
            ('BBA','BBA'),
            ('B.Tech','B.Tech')
        ]
    )

    sem=forms.ChoiceField(
            choices=[
                (1,1),
                (2,2),
                (3,3),
                (4,4),
                (5,5),
                (6,6)
            ]
        )

    def cleaned_enroll_no(self):
        enroll_no=self.cleaned_data['enroll_no']
        data=Students.objects.all()
        for i in data:
            if(i.enroll_no==enroll_no):
                raise forms.ValidationError(
                    "Already Enroll this Number of Student"
                )
        return enroll_no


class UpdateStudent(forms.ModelForm):
    class Meta:
            model=Students
            fields="__all__"
    
        
    name=forms.CharField(
        label="Student Name",
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder':'Enter Student Name',
            }
        ))
    enroll_no=forms.CharField(
        label="Enrollment No",
        widget=forms.TextInput(
            attrs={
                'placeholder':'Enter Enrollment No' 
            }
        ))
    sem=forms.CharField(label="Semester")
            
    course=forms.ChoiceField(
        choices=[
            ('Msc.IT','Msc.IT'),
            ('B.C.A','B.C.A'),
            ('B.com','B.com'),
            ('BBA','BBA'),
            ('B.Tech','B.Tech')
        ]
    )

    sem=forms.ChoiceField(
            choices=[
                (1,1),
                (2,2),
                (3,3),
                (4,4),
                (5,5),
                (6,6)
            ]
        )
    

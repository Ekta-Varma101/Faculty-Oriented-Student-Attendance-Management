from django import forms
from .models import Subjects

class AddSubjects(forms.ModelForm):
    class Meta:
        model=Subjects
        fields="__all__"


    sub_code=forms.CharField(
        label="Subject Code",
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder':'DSC-111',
            }
        )
    )
    subject=forms.CharField(
        label="Subject Name",
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder':'Enter Subject'
            }
        )
    )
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

    
    
    def clean_sub_code(self):
        sub_code=self.cleaned_data['sub_code']
        data=Subjects.objects.all()
        for i in data:
            if(i.sub_code==sub_code):
                raise forms.ValidationError(
                    "Already Exite This code of Subject"
                )
        return sub_code



    def clean(self):
        cleaned_data=super().clean()
        subject=cleaned_data.get('subject')
        course=cleaned_data.get('course')
        sem=int(cleaned_data.get('sem'))
        if subject and course and sem:
            data=Subjects.objects.all()
            count=0
            for i in data:
                
                print(type(i.sem))
                print(type(sem))
                if(i.subject==subject and i.course==course and i.sem==sem):
                    print("hello")
                    count=1

            if(count==1):
                raise forms.ValidationError(
                    "Already Exite this subject in same course ans semester"
                )
        return cleaned_data


class UpdateSubjects(forms.ModelForm):
        class Meta:
            model=Subjects
            fields="__all__"
    
    
        sub_code=forms.CharField(
            label="Subject Code",
            required=True,
            widget=forms.TextInput(
                attrs={
                    'placeholder':'DSC-111',
                }
            )
        )
        subject=forms.CharField(
            label="Subject Name",
            required=True,
            widget=forms.TextInput(
                attrs={
                    'placeholder':'Enter Subject'
                }
            )
        )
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
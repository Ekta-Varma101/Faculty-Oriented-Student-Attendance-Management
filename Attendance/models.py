from django.db import models
from Student.models import Students
from Subject.models import Subjects

# Create your models here.
class Attendance(models.Model):
    student=models.ForeignKey(
        Students,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    subject=models.ForeignKey(
        Subjects,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    date=models.DateField()
    status=models.CharField()

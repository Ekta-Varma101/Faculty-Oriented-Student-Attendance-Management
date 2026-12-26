from django.db import models
from Student.models import Students

# Create your models here.
class Subjects(models.Model):
    subject=models.CharField()
    sub_code=models.CharField()
    course=models.CharField()
    sem=models.IntegerField()

    def __str__(self):
        return self.subject


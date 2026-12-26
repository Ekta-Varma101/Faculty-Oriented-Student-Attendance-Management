from django.db import models

# Create your models here.
class Students(models.Model):
    name=models.CharField()
    enroll_no=models.CharField(primary_key=True)
    course=models.CharField()
    sem=models.IntegerField()

    def __str__(self):
        return self.enroll_no


from django.db import models

class StudentRecord(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    year_level = models.PositiveSmallIntegerField()
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_id} - {self.full_name}"# Create your models here.

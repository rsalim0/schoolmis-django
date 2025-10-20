from django.db import models
from django.utils import timezone
from django.db.models import CASCADE

# Create your models here.

class student(models.Model):
    name = models.CharField(max_length=100)
    classroom = models.CharField(max_length=100)
    
    class Meta:
        db_table = "students"

    def __str__(self):
        return f"{self.name} - {self.classroom}"


class attendance(models.Model):
    student = models.ForeignKey(student, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    present = models.BooleanField(default=False)

    class Meta:
        db_table = "attendance"

    def __str__(self):
        return f"{self.student} - {self.date} - {'Present' if self.present else 'Absent'}"
    
    
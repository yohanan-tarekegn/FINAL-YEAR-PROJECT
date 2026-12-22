import uuid

from django.conf import settings
from django.db import models

# Tables 4.2 and 4.3, only what phase 1 needs. CurriculumVersion is a later phase,
# so Student.curriculum_version is not added yet.


class Department(models.Model):
    department_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    department_code = models.CharField(max_length=20, unique=True)
    department_name = models.CharField(max_length=120)

    def __str__(self):
        return self.department_code


class Programme(models.Model):
    programme_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='programmes')
    programme_code = models.CharField(max_length=30)
    programme_name = models.CharField(max_length=160)

    def __str__(self):
        return self.programme_code


class Student(models.Model):
    student_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    student_number = models.CharField(max_length=40, unique=True)
    admission_year = models.SmallIntegerField()
    academic_status = models.CharField(max_length=30)
    programme = models.ForeignKey(Programme, on_delete=models.PROTECT, related_name='students')


class Staff(models.Model):
    staff_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='staff_profile')
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.PROTECT, related_name='staff')
    staff_number = models.CharField(max_length=40, unique=True)
    staff_type = models.CharField(max_length=40)

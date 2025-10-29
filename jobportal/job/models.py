from django.db import models
from django.contrib.auth.models import User
from datetime import date


# Create your models here.

class StudentUser(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=50, null=True)
    email = models.EmailField(unique=True)
    number = models.CharField(max_length=10,null=True)
    gender = models.CharField(max_length=15,null=True)
    # type = models.CharField(max_length=15,null=True)
    password = models.CharField(max_length=128,null=True)
    image = models.FileField(null=True)

    def __str__(self):
        return self.user.name


class Recruiter(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100,null=True)
    email = models.CharField(max_length=50,null=True)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    company = models.CharField(max_length=100,null=True)
    password = models.CharField(max_length=128,null=True)
    status = models.CharField(max_length=20, default="pending")
    gender = models.CharField(max_length=10,null=True)
    file = models.FileField(upload_to="recruiter_files/", null=True, blank=True)

    def __str__(self):
        return self.name


   

class Jobs(models.Model):
    recruiter = models.ForeignKey(Recruiter, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    title = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=12, decimal_places=2)
    image = models.FileField()
    description =models.CharField(max_length=300)
    experience = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    skills = models.CharField(max_length=100)
    creationdate = models.DateField()

    def __str__(self):
        return self.title

class Apply(models.Model):
    job = models.ForeignKey(Jobs, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentUser,on_delete=models.CASCADE)
    resume = models.FileField(null=True)
    applydate = models.DateField(default=date)
    def __str__(self):
        return str(self.id)

   
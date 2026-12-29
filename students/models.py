from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(
    max_length=10,
    choices=[
        ('Male', 'Male'),
        ('Female', 'Female')
    ],
    blank=True,
    default=''
)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    dob = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
    

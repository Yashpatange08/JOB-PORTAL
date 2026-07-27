from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser): 
    ROLE_CHOICE = [('employer','Employer'),
                   ('seeker','job Seeker')]

    role = models.CharField(max_length=20,choices=ROLE_CHOICE,default ='seeker')
    def __str__(self):
        return self.username
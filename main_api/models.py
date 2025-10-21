from django.db import models

# Create your models here.

class Company(models.Model):
    TYPE_CHOICES = (('PR','private'),('PB','public'))  #  (actual value, human readable name)
    company_id = models.AutoField(primary_key=True,serialize=True)
    name = models.CharField(max_length=55)
    location = models.CharField(max_length=50)
    about = models.TextField()
    c_type = models.CharField(max_length=15,choices=TYPE_CHOICES)     # PB: public , PR: private
    added_date = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name + "--" + self.location


class Employee(models.Model):
    name = models.CharField(max_length=70)
    email = models.CharField(max_length=50)
    address = models.CharField(max_length=150)
    phone = models.CharField(max_length=10)
    about = models.TextField()
    position = models.CharField(max_length=10,choices=(('M','manager'),
                                                       ('SD','software developer'),
                                                       ('PL','project leader')
                                                       ))
    
    company = models.ForeignKey(Company, on_delete= models.CASCADE) 

    def __str__(self):
        return self.name
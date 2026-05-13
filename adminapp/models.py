from django.db import models

class Admin(models.Model): 
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    address = models.TextField()
    password = models.CharField(max_length=100)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "admin"

    def __str__(self):
        return self.name


class Employee(models.Model):

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    address = models.TextField()
    mobile = models.CharField(max_length=15)
    email = models.EmailField()
    designation = models.CharField(max_length=100)
    salary = models.IntegerField()
    status = models.CharField(max_length=20)
    password = models.CharField(max_length=100)
    employee_image = models.ImageField(upload_to='employees/', null=True, blank=True)
    date_of_join = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "employee"

    def __str__(self):
        return self.name
class Customer(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="Active")
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "customer"

    def __str__(self):
        return self.name

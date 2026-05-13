from django.db import models
from adminapp.models import Employee    


class Product(models.Model):

    product_code = models.CharField(primary_key=True, max_length=20)

    employee = models.ForeignKey('adminapp.Employee', on_delete=models.CASCADE)

    category = models.CharField(max_length=100)

    product_name = models.CharField(max_length=200)

    description = models.TextField()

    cost = models.DecimalField(max_digits=10, decimal_places=2)

    discount = models.IntegerField()

    quantity = models.IntegerField()

    product_pic1 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic2 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic3 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic4 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic5 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic6 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic7 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic8 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic9 = models.ImageField(upload_to='products/', null=True, blank=True)
    product_pic10 = models.ImageField(upload_to='products/', null=True, blank=True)

    status = models.CharField(max_length=20)

    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "product"
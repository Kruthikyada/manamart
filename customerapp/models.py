from django.db import models
from adminapp.models import Customer
from employeeapp.models import Product


class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "cart"


# ================= BANK =================

class Bank(models.Model):

    CARD_CHOICES = [
        ('debit', 'Debit Card'),
        ('credit', 'Credit Card'),
    ]

    name = models.CharField(max_length=100)
    account_no = models.CharField(primary_key=True, max_length=20)
    address = models.TextField()
    account_type = models.CharField(max_length=50)

    balance = models.DecimalField(max_digits=10, decimal_places=2)

    card_type = models.CharField(max_length=10, choices=CARD_CHOICES)
    cvv = models.IntegerField()
    expiry_date = models.DateField()

    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "bank"


# ================= TRANSACTIONS =================

class Transaction(models.Model):
    from_account = models.CharField(max_length=20)
    to_account = models.CharField(max_length=20)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "transaction"


# ================= ORDER =================

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.IntegerField()

    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(max_length=50, default="Placed")

    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "orders"
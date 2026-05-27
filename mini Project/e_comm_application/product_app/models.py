from django.db import models


class Product(models.Model):
    p_name = models.CharField(max_length=100)
    p_type = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()

    def __str__(self):
        return self.p_name


class Cart(models.Model):
    cart_id = models.AutoField(primary_key=True)
    product_id = models.IntegerField()
    p_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return str(self.cart_id)

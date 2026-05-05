from django.db import models
from django.contrib.auth.models import User
from my_admin.models import Dress



class CustomerCart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    product = models.ForeignKey(Dress, on_delete=models.CASCADE, null=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return str(self.user)


class CustomerOrder(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    grand_total = models.PositiveIntegerField(default=0)
    order_date = models.DateField(auto_now_add=True)
    payment_status = models.CharField(max_length=100, default='Pending')


class CustomerOrderProduct(models.Model):
    customer_order = models.ForeignKey(CustomerOrder, on_delete=models.CASCADE, null=True,related_name='items')
    product = models.ForeignKey(Dress, on_delete=models.CASCADE, null=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.PositiveIntegerField(default=0)

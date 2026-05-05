from django.db import models
from django.contrib.auth.models import User



class Dress(models.Model):
    product_name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='products/')
    description = models.TextField()
    size = models.CharField(max_length=10, null=True)
    price = models.DecimalField(max_digits=8,decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class CustomerProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name='customer_profile')
    phone_number = models.CharField(max_length=11)
    address = models.TextField()
    city = models.CharField(max_length=11)
    pincode = models.CharField(max_length=11)
    alt_number = models.CharField(max_length=11)

    def __str__(self):
        return self.user.username



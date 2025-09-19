from django.db import models
from django.core.validators import RegexValidator

class Registerpage(models.Model):
    username = models.CharField(max_length=50,blank=False,null=False )
    email = models.EmailField(max_length=50,blank=False,null=False)
    password = models.CharField(max_length=50,blank=False, null=False)
    phone_num=models.CharField(max_length=10,validators=[RegexValidator(r'^\+?1?\d{10}$','Enter a vaild phone no')],blank=False,null=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
    
class Product(models.Model):
    product_category=models.CharField(max_length=50,blank=False,null=False)
    product_name=models.CharField(max_length=50,blank=False,null=False)
    product_image=models.URLField(max_length=10000, blank=False,null=False)
    product_price=models.IntegerField(blank=False,null=False)
    product_add_at=models.DateTimeField(auto_now_add=True)
     
    def __str__(self):
        return self.product_name
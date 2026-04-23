from django.db import models


class Product(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.IntegerField(default=0)
    amount = models.IntegerField(default=0)
    product_id = models.CharField(max_length=50)
    image = models.FileField(upload_to="product_image")


    def __str__(self):
        return self.title
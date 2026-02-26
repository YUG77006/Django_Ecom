from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('mobile', 'Mobile'),
        ('laptop', 'Laptop'),
    ]
    
    name = models.CharField(max_length=100)
    desc = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='post_images/', null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='mobile')
    
    def __str__(self):
        return self.name
from django.db import models

# Create your models here.


class Cateogry(models.Model):
    title = models.CharField(max_length=244)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    

class Product(models.Model):
    category = models.ForeignKey(Cateogry, on_delete=models.CASCADE)
    title = models.CharField(max_length=244)
    price = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
class Mashina(models.Model):
    name = models.CharField(max_length=255)
    brend = models.CharField(max_length=50)
    price = models.IntegerField()

    def __str__(self):
        return self.name 
    
class Phone(models.Model):
    name = models.CharField(max_length=255)
    brend = models.CharField(max_length=50)
    price = models.IntegerField()
    is_active = models.BooleanField()

    def __str__(self):
        return self.name
    

class Lcenter(models.Model):
    name = models.CharField(max_length=255)
    students_count = models.IntegerField(default=0)
    is_active = models.BooleanField()
    address = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Movie(models.Model):
    name = models.CharField(max_length=255)
    views_count = models.IntegerField()
    company = models.CharField(max_length=20)

    def __str__(self):
        return self.name





# Mashina | name, brend, price
# Phone | name, brend, price, is_active




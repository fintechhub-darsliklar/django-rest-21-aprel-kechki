from django.db import models
from users.models import User
# Create your models here.

class Notebook(models.Model):
    name = models.CharField(max_length=244)
    brend = models.CharField(max_length=244)
    info = models.TextField(blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name



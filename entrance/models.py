from django.db import models

# Create your models here.



class Cars(models.Model):
    model = models.CharField(max_length=30)
    color = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10,decimal_places=1)
    invented_year = models.DateField()


    def __str__(self) -> str:
        return self.model

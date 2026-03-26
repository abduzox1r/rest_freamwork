from django.db import models

class Films(models.Model):
    name = models.CharField(max_length=200)
    time= models.TimeField()
    invented_year = models.DateField()
    description = models.TextField()
    def __str__(self):
        return self.name
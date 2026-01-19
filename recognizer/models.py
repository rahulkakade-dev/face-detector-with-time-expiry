from django.db import models

class PersonLog(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    photo = models.ImageField(upload_to="persons/")
    allowed_minutes = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

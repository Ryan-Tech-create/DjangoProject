from django.db import models

# Create your models here.
class Contact(models.Model):
    FullName = models.CharField(max_length=50)
    Email = models.EmailField()
    Message = models.TextField()
    created_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.FullName
from django.db import models

class ContactUsModel(models.Model):
    fullname = models.CharField(max_length=200)
    email = models.EmailField(max_length=100)
    subject = models.CharField(max_length=300, null=True, blank=True)
    text = models.TextField()
    created_deate = models.DateTimeField(auto_now_add=True)
    is_read_by_admin = models.BooleanField(default=False)

    def __str__(self):
        return self.fullname
    
# Create your models here.

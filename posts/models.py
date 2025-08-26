from tabnanny import verbose
from django.db import models
from articles.models import category

class MiniPosts(models.Model):
    short_description = models.CharField(max_length=225)
    category = models.ForeignKey(category, on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to='images/miniposts')
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'MiniPost'
        verbose_name_plural = 'MiniPosts'
# Create your models here.

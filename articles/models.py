from django.db import models
from django.utils.text import slugify

class category(models.Model):
    title = models.CharField(max_length=200)
    is_active = models.BooleanField()

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'

class articles(models.Model):
    title = models.CharField(max_length=200)
    category = models.ForeignKey(category, on_delete=models.CASCADE, null=True, blank=True)
    short_description = models.CharField(max_length=225,null=True, blank=True)
    text = models.TextField()
    slug = models.SlugField(blank=True,unique=True)
    image = models.ImageField(upload_to='images/posts')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    
    class Meta:
        verbose_name = 'article'
        verbose_name_plural = 'articles'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while articles.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        return super().save(*args, **kwargs)


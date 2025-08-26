from django.contrib import admin
from . import models

class ArticlesAdmin(admin.ModelAdmin):
    # list_filter = ('category','is_active')
    list_display = ('title', 'category','created_date','image','text')

admin.site.register(models.articles,ArticlesAdmin)
admin.site.register(models.category)



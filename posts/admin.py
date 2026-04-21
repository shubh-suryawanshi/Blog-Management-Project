from django.contrib import admin
from .models import Post

# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'is_featured')

admin.site.register(Post, PostAdmin)

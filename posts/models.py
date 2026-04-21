from django.db import models
from django.core.exceptions import ValidationError
import re
# Create your models here.

class Post(models.Model):
    title = models.CharField(max_length=150)
    content = models.TextField()
    author = models.CharField(max_length=100)
    published_date = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False) 

    def clean(self):
        if not self.title:
            raise ValidationError("Field cannot be empty")
        
        if len(self.content) < 20:
            raise ValidationError("Minimum 20 characters required")
        
        if re.search(r'/d', self.author):
            raise ValidationError("Name should not content No")
        
    def __str__(self):
        return self.title
    

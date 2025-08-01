from django.db import models

# Create your models here.

       
from django.db import models
from django.urls import reverse


class Review(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(default='anonymous@example.com')  # Added default
    message = models.TextField()
    rating = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.name}"
        
    
    def get_absolute_url(self):
        return reverse('review_detail', kwargs={'pk': self.pk})
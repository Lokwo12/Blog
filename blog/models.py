from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=200)
    # This image field allows you to change the site visuals from Admin
    image = models.ImageField(upload_to='blog_images/', blank=True, null=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
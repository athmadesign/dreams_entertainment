from django.db import models

# Create your models here.

class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='banners/', help_text='Upload banner image')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
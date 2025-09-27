from django.db import models

# Create your models here.

class myGallery(models.Model):
    image_catagory = models.CharField(max_length=50)
    image = models.ImageField(upload_to="myimages")
    uploadded_time = models.DateTimeField(auto_now_add=True)


class image_catagories(models.Model):
    category = models.CharField(max_length=150)
    def __str__(self):
        return self.category
    
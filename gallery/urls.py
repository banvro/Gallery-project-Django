from django.urls import path
from gallery import views

urlpatterns = [
   path("", views.homegallery, name = "home"),
   path("gallery", views.gallery, name = "galery"),
   path("upload", views.uploadimage, name = "upload"),

   # save image
   path("upload-image", views.uplaodingiiamge, name = "imgupload"),
   path("upload-multiple-image", views.uplode_multiple_images, name = "mimg"),
]
from django.shortcuts import render, redirect
from gallery.models import image_catagories, myGallery
# Create your views here.

def homegallery(request):
    catagories = image_catagories.objects.all()
    last_20_images = myGallery.objects.all().order_by("-id")[:10]
    return render(request, "homepage.html", {"catagories" : catagories, "last_20_images" : last_20_images})




def gallery(request):
    catagories = image_catagories.objects.all()
    
    query = request.GET.get("cat")

    catagory_name = query

    if query:
        images = myGallery.objects.filter(image_catagory = query)
        total_images = myGallery.objects.filter(image_catagory = query).count()

    else:
        images = myGallery.objects.all()
        total_images = myGallery.objects.all().count()


    return render(request, "mygallery.html", {"catagories" : catagories, "images" : images, "total_images" : total_images, "catagory_name" : catagory_name})



def uploadimage(request):
    catagories = image_catagories.objects.all()
    return render(request, "uploadimage.html", {"catagories" : catagories})

def uplaodingiiamge(request):
    if request.method == "POST":
        img_cat = request.POST.get("catagory")
        img = request.FILES.get("img")

        myGallery.objects.create(image_catagory = img_cat, image = img)

        return redirect("home")


def uplode_multiple_images(request):
    if request.method == "POST":
        cat = request.POST.get("catagory")
        images = request.FILES.getlist("img")

        if cat and images:
            for img in images:
                myGallery.objects.create(image_catagory = cat, image = img)

        return redirect("home")
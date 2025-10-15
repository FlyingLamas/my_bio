from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse


# I have removed the following page, since i wanted to create only a single page. 
# def bio(request):
#     return HttpResponse("This is my Biography!")


def index(request):
    return render(request, "bio/index.html")



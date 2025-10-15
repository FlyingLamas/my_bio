from django.urls import path
from . import views


urlpatterns = [
    # Removed the following url, since i want to create only a single page.
    # path("", views.bio, name = "my-bio"),
    path("", views.index, name = "index-name")
]



from django.urls import path
from .views import create , read , update, delete

urlpatterns = [
    path("create/" , create , name="create") , 
    path("home/" , read , name = "home"),
    path("update/<int:id>/" , update , name="update"),
    path("delete/<int:id>/" , delete , name = "delete")
]
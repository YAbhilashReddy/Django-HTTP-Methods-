from django.urls import path 
from .views import users , create , update , delete

urlpatterns = [
    path("users/" , users),
    path("create/" , create),
    path("update/<int:id>/" , update),
    path("delete/<int:id>/" , delete),
]
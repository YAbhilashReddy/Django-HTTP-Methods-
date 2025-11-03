from django.shortcuts import render
from django.http import HttpResponse , JsonResponse
from .models import MyUser
from rest_framework.decorators import api_view

# Create your views here.

@api_view(["GET"])
def users(request):
    data = MyUser.objects.values()
    return JsonResponse(list(data), safe=False)
    # return HttpResponse(data)

@api_view(["POST"])
def create(request):
    # print(request.data)   
    # info = request.data.get("email") , request.data.get("password")
    # print(info)
    MyUser.objects.create(email = request.data.get("email") , password = request.data.get("password"))
    return HttpResponse("Successfully Added...")

@api_view(["PUT"])
def update(request , id):
    info = MyUser.objects.get(id=id)
    info.email = request.data.get("email")
    info.password = request.data.get("password")
    info.save()
    return HttpResponse("Update")

@api_view(["delete"])
def delete(request , id):
    del_rec = MyUser.objects.get(id=id)
    del_rec.delete()
    return HttpResponse("deleted")
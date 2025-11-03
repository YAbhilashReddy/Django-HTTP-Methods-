from django.shortcuts import render , redirect , get_object_or_404
from django.http import HttpResponse
from .models import minipro

# Create your views here.

def create(request):
    if(request.method == "POST"):
        minipro.objects.create(
            name = request.POST.get("name") ,
            userid = request.POST.get("userid") , 
            location = request.POST.get("location"),
            branch = request.POST.get("branch"),
        )
        return redirect("home")
    return render(request , "create.html")

def read(request):
    info = minipro.objects.values()
    data = {"details" : info}
    return render(request , "home.html" , data)

def update(request , id):
    record = get_object_or_404(minipro , id=id)
    if(request.method == "POST"):
        record.name = request.POST.get("name")
        record.userid = request.POST.get("userid")
        record.location  = request.POST.get("location")
        record.branch = request.POST.get("branch")
        record.save()
        return redirect("home")
    context = {"record" : record}
    return render(request , "update.html" , context)

def delete(request , id):
    delete_record = get_object_or_404(minipro , id=id)
    delete_record.delete()
    return redirect("home")
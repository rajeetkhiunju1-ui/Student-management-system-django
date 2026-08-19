from django.shortcuts import render
from django.http import HttpResponse
from .models import *   
def home(request):
    return HttpResponse("Hello this is home page")

def student(request):
    students=Student.objects.all()
    if request.method=="POST":
        if request.POST.get("action")=="delete":
            s=Student.objects.get(id=request.POST["stdid"])
            s.delete()
        elif request.POST.get("action")=="update_form":
            s=Student.objects.get(id=request.POST["stdid"])
            return render(request,"student.html",{"students":students,"edit_student":s})
        elif request.POST.get("action")=="update":
            s=Student.objects.get(id=request.POST["stdid"])
            name=request.POST.get("name")
            age=request.POST.get("age")
            email=request.POST.get("email")
            address=request.POST.get("address")
            grade=request.POST.get("grade")
            s.name=name
            s.age=age
            s.email=email
            s.address=address
            s.grade=grade
            s.save()
        else:
            name=request.POST.get("name")
            age=request.POST.get("age")
            email=request.POST.get("email")
            address=request.POST.get("address")
            grade=request.POST.get("grade")
            s=Student(
                name=name,
                age=age,
                email=email,
                address=address,
                grade=grade
            )
            s.save()    
    students=Student.objects.all()
    return render(request,"student.html",{"students":students})


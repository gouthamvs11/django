from django.shortcuts import render
from .models import Student

def classroom_view(request):
    students = Student.objects.all()
    return render(request, "students/classroom.html", {
        "students": students
    })

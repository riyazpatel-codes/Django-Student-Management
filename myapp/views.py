from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def index(request):
    return redirect('displayStudent')


def insert(request):
    return render(request, 'insert.html')


def insertData(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            contact=request.POST.get('contact'),
            course=request.POST.get('course'),
            fees=request.POST.get('fees'),
        )
        return redirect('displayStudent')
    return redirect('insert')


def displayData(request):
    std_records = Student.objects.all().order_by('-id')
    return render(request, 'display.html', {'std_records': std_records})


def updateStudent(request, id):
    stdData = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        stdData.name = request.POST.get('name')
        stdData.email = request.POST.get('email')
        stdData.contact = request.POST.get('contact')
        stdData.course = request.POST.get('course')
        stdData.fees = request.POST.get('fees')
        stdData.save()
        return redirect('displayStudent')
    return render(request, 'update.html', {'std': stdData})


def deleteStudent(request, id):
    std = get_object_or_404(Student, id=id)
    std.delete()
    return redirect('displayStudent')

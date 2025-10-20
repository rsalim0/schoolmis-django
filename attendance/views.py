from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import student, attendance
from .forms import StudentForm, AttendanceForm

def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mark_attendance')
    else:
        form = StudentForm()
    return render(request, 'attendance/add_student.html', {'form':form})



def mark_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            attendance = form.save(commit=False)
            attendance.date = timezone.now().date()
            attendance.save()
            messages.success(request, 'Attendance marked successfully!')
            return redirect('mark_attendance')
    else:
        form = AttendanceForm()
    
    students = student.objects.all()
    date = timezone.now().date()
    
    return render(request, 'attendance/mark_attendance.html', {
        'form': form,
        'students': students,
        'date': date
    })
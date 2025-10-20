from re import S
from django import forms
from django.forms import widgets
from .models import student, attendance

class StudentForm(forms.ModelForm):
    class Meta:
       model = student
       fields = ['name', 'classroom']
       widgets = {
        'name':forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter student name'
        }),
        'classroom':forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter classroom name'
        })
       }

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = attendance
        fields = ['student', 'present']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'present': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

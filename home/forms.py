from django import forms
from .models import Student , Marks , Attendance
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']


class MarksForm(forms.ModelForm):
    class Meta:

        model = Marks
        fields = ['subject','marks']



class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['status']
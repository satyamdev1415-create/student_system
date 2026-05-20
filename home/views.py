from django.shortcuts import render,redirect
from .models import Student , Attendance , Marks
from .forms import StudentForm,RegisterForm,MarksForm, AttendanceForm
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required


def register_view(request):
    form = RegisterForm()

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request, 'register.html',{'form':form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username,password=password)

        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def home(request):

    query = request.GET.get('search')

    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    total_students = Student.objects.count()

    total_marks = Marks.objects.count()

    total_attendance = Attendance.objects.count()
    context = {
        'students': students,
        'total_students': total_students,
        'total_marks': total_marks,
        'total_attendance': total_attendance,
    }

    return render(request, 'home.html', context)



@login_required
def add_student(request):
    form = StudentForm()

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'add_student.html',{'form':form})

@login_required
def student_detail(request,id):
    student = Student.objects.get(id=id)

    attendance = Attendance.objects.filter(student=student)

    marks = Marks.objects.filter(student=student)

    context = {
        'student': student,
        'attendance': attendance,
        'marks': marks
    }

    return render(request, 'student_detail.html', context)



@login_required
def edit_student(request, id):

    student = Student.objects.get(id=id)

    form = StudentForm(instance=student)

    if request.method == 'POST':

        form = StudentForm(request.POST,request.FILES, instance=student)

        if form.is_valid():

            form.save()

            return redirect('home')

    return render(request, 'edit_student.html', {'form': form})



@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':

        student.delete()

        return redirect('home')

    return render(request, 'delete_student.html',{'student':student})


@login_required
def add_marks(request, id):

    student = Student.objects.get(id=id)

    form = MarksForm()

    if request.method == 'POST':

        form = MarksForm(request.POST)

        if form.is_valid():

            marks = form.save(commit=False)

            marks.student = student

            marks.save()

            return redirect('student_detail', id=student.id)

    return render(request, 'add_marks.html', {
        'form': form,
        'student': student
    })



@login_required
def add_attendance(request, id):
    student = Student.objects.get(id=id)

    form = AttendanceForm()

    if request.method == 'POST':
        form = AttendanceForm(request.POST)

        if form.is_valid():

            attendance = form.save(commit=False)

            attendance.student = student

            attendance.save()

            return redirect('student_detail', id=student.id)

    return render(request, 'add_attendance.html', {
        'form': form,
        'student': student
    })
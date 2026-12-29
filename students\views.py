
from django.shortcuts import render, redirect
from .models import Student
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from openpyxl import Workbook
from django.http import HttpResponse


@login_required
def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        dob = request.POST.get('dob') or None
        gender = request.POST.get('gender')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            age=age,
            dob=dob,
            gender=gender,
            email=email,
            phone=phone,
            course=course
        )

        messages.success(request, 'Student Registered Successfully')
        return redirect('student_list')

    return render(request, 'students/register.html')



@login_required
def student_list(request):
    search = request.GET.get('search')

    if search:
        students = Student.objects.filter(name__icontains=search)
    else:
        students = Student.objects.all()

    total_students = Student.objects.count()

    male_students = Student.objects.filter(
        gender='Male'
    ).count()

    female_students = Student.objects.filter(
        gender='Female'
    ).count()

    total_courses = Student.objects.values(
        'course'
    ).distinct().count()

    # Pagination
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'students/student_list.html', {
        'students': page_obj,
        'total_students': total_students,
        'male_students': male_students,
        'female_students': female_students,
        'total_courses': total_courses,
        'page_obj': page_obj,
    })


@login_required
def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.age = request.POST.get('age')
        student.dob = request.POST.get('dob') or None
        student.gender = request.POST.get('gender')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.course = request.POST.get('course')

        student.save()

        messages.success(request, 'Student Updated Successfully')
        return redirect('student_list')

    return render(request, 'students/edit_student.html',
                  {'student': student})


@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student Deleted Successfully')
        return redirect('student_list')

    return render(request, 'students/delete_student.html',
                  {'student': student})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('student_list')

        else:
            return render(request, 'registration/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'registration/login.html')


def user_logout(request):
    logout(request)
    return redirect('user_login')
@login_required
def export_students_excel(request):
    students = Student.objects.all()

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = 'Students'

    worksheet.append([
        'Name',
        'Age',
        'Date of Birth',
        'Gender',
        'Email',
        'Phone',
        'Course'
    ])

    for student in students:
        worksheet.append([
            student.name,
            student.age,
            student.dob.strftime('%d-%m-%Y') if student.dob else '',
            student.gender,
            student.email,
            student.phone,
            student.course
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = 'attachment; filename="student_details.xlsx"'

    workbook.save(response)

    return response

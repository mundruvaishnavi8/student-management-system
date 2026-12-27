
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# 1. Display all students
# 1. Display and Search students
def student_list(request):
    search_query = request.GET.get('search', '')

    if search_query:
        students = Student.objects.filter(
            name__icontains=search_query
        ) | Student.objects.filter(
            email__icontains=search_query
        )
    else:
        students = Student.objects.all()

    return render(request, 'students/student_list.html', {
        'students': students,
        'search_query': search_query
    })


# 2. Register a new student
def student_register(request):
    error = ""

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone', '').strip()
        age = request.POST.get('age')
        address = request.POST.get('address', '').strip()

        if Student.objects.filter(email__iexact=email).exists():
            error = "This email address is already registered."

        else:
            Student.objects.create(
                name=name,
                email=email,
                phone=phone,
                age=age,
                address=address
            )
            return redirect('student_list')

    return render(request, 'students/student_register.html', {
        'error': error
    })

# 3. Edit student
def student_edit(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.age = request.POST.get('age')
        student.address = request.POST.get('address')
        student.save()

        return redirect('student_list')

    return render(request, 'students/student_edit.html', {'student': student})


# 4. Delete student# Secure Delete Student
def student_delete(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return redirect('student_list')


# 5. Student Dashboard
def dashboard(request):
    total_students = Student.objects.count()

    return render(request, 'students/dashboard.html', {
        'total_students': total_students
    })

# 6. View Student Details
def student_details(request, student_id):
    student = get_object_or_404(Student, student_id=student_id)

    return render(request, 'students/student_details.html', {
        'student': student
    })

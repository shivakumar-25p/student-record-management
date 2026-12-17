from django.contrib import messages
from django.db.models import Avg, Count, Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
import csv

from .forms import StudentForm
from .models import Student


def student_list(request):
    students = Student.objects.all()
    query = request.GET.get('q', '').strip()

    if query:
        students = students.filter(
            Q(student_name__icontains=query) | Q(roll_number__icontains=query)
        )

    all_students = Student.objects.all()
    department_counts = list(
        all_students.values('department')
        .annotate(total=Count('id'))
        .order_by('department')
    )
    gender_counts = list(
        all_students.values('gender')
        .annotate(total=Count('id'))
        .order_by('gender')
    )
    return render(request, 'student_list.html', {
        'students': students,
        'total_students': all_students.count(),
        'average_marks': all_students.aggregate(average=Avg('marks'))['average'],
        'department_labels': [item['department'] for item in department_counts],
        'department_counts': [item['total'] for item in department_counts],
        'gender_labels': [item['gender'] for item in gender_counts],
        'gender_counts': [item['total'] for item in gender_counts],
        'recent_students': all_students.order_by('-pk')[:5],
        'top_students': all_students.order_by('-marks', 'student_name')[:5],
        'q': query,
    })


def export_students(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'
    writer = csv.writer(response)
    writer.writerow([
        'Roll Number', 'Name', 'Age', 'Gender', 'Department',
        'Email', 'Phone', 'Marks',
    ])
    for student in Student.objects.all().order_by('roll_number'):
        writer.writerow([
            student.roll_number,
            student.student_name,
            student.age,
            student.gender,
            student.department,
            student.email,
            student.phone,
            student.marks,
        ])
    return response


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('students:student_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


def edit_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('students:student_list')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm(instance=student)

    return render(request, 'edit_student.html', {
        'form': form,
        'student': student,
    })


def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('students:student_list')

    return redirect('students:student_list')

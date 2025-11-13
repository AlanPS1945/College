from django.shortcuts import render,redirect,get_object_or_404
from.models import Course,Student

# Create your views here.
def course(request):
    return render(request,'course.html')

def add_course(request):
    if request.method=='POST': 
        coursename=request.POST['course']
        fees=request.POST['fee']
        crs=Course(coursename=coursename,fees=fees)
        crs.save()
        return redirect('student')
    
def student(request):
    crs=Course.objects.all()
    return render(request,'student.html',{'course':crs})

def add_student(request):
    if request.method=='POST': 
        name=request.POST['name']
        adrs=request.POST['address']
        age=request.POST['age']
        date=request.POST['date']
        course=request.POST['c']
        crs=Course.objects.get(id=course)
        std=Student(studentname=name,address=adrs,age=age,joiningdate=date,course=crs)
        std.save()
        return redirect('show_details')
    
def show_details(request):
    std=Student.objects.all()
    return render(request,'show_details.html',{'student':std})

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    # exclude the current student's course
    courses = Course.objects.exclude(id=student.course.id) if student.course else Course.objects.all()
    return render(request, 'edit_student.html', {'student': student, 'courses': courses})




def update_student(request, id):
    if request.method == 'POST':
        student = get_object_or_404(Student, id=id)
        student.studentname = request.POST.get('name')
        student.address = request.POST.get('address')
        student.age = request.POST.get('age')
        student.joiningdate = request.POST.get('date')

        course_id = request.POST.get('c')  # match HTML
        if course_id:
            student.course = Course.objects.get(id=course_id)

        student.save()
        return redirect('show_details')



def delete_student(request, id):
    std = Student.objects.get(id=id)
    if request.method == "POST":
        std.delete()
        return redirect('show_details')
    return render(request, 'delete_student.html', {'student': std})

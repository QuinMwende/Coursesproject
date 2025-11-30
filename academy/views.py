# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Trainer, Announcement
from datetime import date

# ---------- COURSES ----------
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses.html', {"items": courses})


def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    return render(request, 'course_detail.html', {"item": course})


def course_create(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        description = request.POST.get("description")
        duration = request.POST.get("duration")

        Course.objects.create(
            title=title,
            description=description,
            duration=duration
        )
        return redirect('course_list')

    return render(request, 'course_create.html')


# ---------- TRAINERS ----------
def trainer_list(request):
    trainers = Trainer.objects.all()
    return render(request, 'trainers.html', {"items": trainers})


def trainer_detail(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    return render(request, 'trainer_detail.html', {"item": trainer})


def trainer_create(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        bio = request.POST.get("bio")
        exp = request.POST.get("experience_years")

        Trainer.objects.create(
            name=name,
            bio=bio,
            experience_years=exp
        )
        return redirect('trainer_list')

    return render(request, 'trainer_create.html')


# ---------- ANNOUNCEMENTS ----------
def announcement_list(request):
    announcements = Announcement.objects.all()
    return render(request, 'announcements.html', {"items": announcements})


def announcement_detail(request, id):
    announcement = get_object_or_404(Announcement, id=id)
    return render(request, 'announcement_detail.html', {"item": announcement})


def announcement_create(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        message = request.POST.get("message")

        Announcement.objects.create(
            title=title,
            message=message,
            date_posted=date.today()
        )
        return redirect('announcement_list')

    return render(request, 'announcement_create.html')

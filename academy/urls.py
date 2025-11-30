from django.urls import path
from . import views

urlpatterns = [
    # Courses
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:id>/', views.course_detail, name='course_detail'),
    path('courses/create/', views.course_create, name='course_create'),

    # Trainers
    path('trainers/', views.trainer_list, name='trainer_list'),
    path('trainers/<int:id>/', views.trainer_detail, name='trainer_detail'),
    path('trainers/create/', views.trainer_create, name='trainer_create'),

    # Announcements
    path('announcements/', views.announcement_list, name='announcement_list'),
    path('announcements/<int:id>/', views.announcement_detail, name='announcement_detail'),
    path('announcements/create/', views.announcement_create, name='announcement_create'),
]

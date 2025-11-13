from django.urls import path
from .import views

urlpatterns = [
    path('',views.course,name='course'),
    path('add_course',views.add_course,name='add_course'),
    path('student',views.student,name='student'),
    path('add_student',views.add_student,name='add_student'),
    path('show_details',views.show_details,name='show_details'),
    path('edit_student/<int:id>/', views.edit_student, name='edit_student'),
    path('update_student/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),

]
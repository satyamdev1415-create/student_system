from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-student/', views.add_student, name='add_student'),
    path('student/<int:id>/',views.student_detail, name='student_detail'),
    path('edit-student/<int:id>/', views.edit_student, name='edit_student'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

    path('add-marks/<int:id>/',views.add_marks, name='add_marks'),

   path('add-attendance/<int:id>/', views.add_attendance, name='add_attendance')
]






















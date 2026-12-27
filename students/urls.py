from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),

    path('register/', views.student_register, name='student_register'),

    path('edit/<int:student_id>/', views.student_edit, name='student_edit'),

    path('delete/<int:student_id>/', views.student_delete, name='student_delete'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('details/<int:student_id>/', views.student_details, name='student_details'),
]
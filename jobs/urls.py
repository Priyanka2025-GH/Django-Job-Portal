
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('job/<int:job_id>/', views.job_detail, name='job_detail'),

    path('post-job/', views.post_job, name='post_job'),

    path('edit-job/<int:job_id>/', views.edit_job, name='edit_job'),

    path('delete-job/<int:job_id>/', views.delete_job, name='delete_job'),

    path('toggle-job-status/<int:job_id>/', views.toggle_job_status, name='toggle_job_status'),

    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),

    path('my-applications/', views.my_applications, name='my_applications'),

    path('recruiter-dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),
]

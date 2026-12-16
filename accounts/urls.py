
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('candidate/register/', views.candidate_register, name='candidate_register'),
    path('recruiter/register/', views.recruiter_register, name='recruiter_register'),

    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # Change Password
    path(
        'change-password/',
        auth_views.PasswordChangeView.as_view(
            template_name='accounts/change_password.html',
            success_url='/accounts/change-password/done/'
        ),
        name='password_change'
    ),

    path(
        'change-password/done/',
        auth_views.PasswordChangeDoneView.as_view(
            template_name='accounts/change_password_done.html'
        ),
        name='password_change_done'
    ),

    path('candidate/dashboard/', views.candidate_dashboard, name='candidate_dashboard'),
    
    path('candidate/profile/', views.candidate_profile, name='candidate_profile'),

    path('candidate/edit-profile/', views.edit_candidate_profile, name='edit_candidate_profile'),

    path('recruiter/dashboard/', views.recruiter_dashboard, name='recruiter_dashboard'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Admin Profile Management
    path('manage-candidates/', views.manage_candidates, name='manage_candidates'),
    path('manage-recruiters/', views.manage_recruiters, name='manage_recruiters'),

    path('delete-candidate/<int:profile_id>/', views.delete_candidate, name='delete_candidate'),
    path('delete-recruiter/<int:profile_id>/', views.delete_recruiter, name='delete_recruiter'),

    path('manage-applications/', views.manage_applications, name='manage_applications'),
    path('update-application-status/<int:application_id>/', views.update_application_status, name='update_application_status'),

    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='accounts/password_reset.html',
            email_template_name='accounts/password_reset_email.html',
            success_url='/accounts/password-reset/done/'
        ),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='accounts/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='accounts/password_reset_confirm.html',
            success_url='/accounts/reset/done/'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='accounts/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),

    path(
        'recruiter/profile/',
        views.recruiter_profile,
        name='recruiter_profile'
    ),

    path(
        'recruiter/edit-profile/',
        views.edit_recruiter_profile,
        name='edit_recruiter_profile'
    )
]

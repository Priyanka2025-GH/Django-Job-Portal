
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from django.db.models import Count, Q

from .forms import CandidateRegistrationForm, RecruiterRegistrationForm, CandidateProfileUpdateForm, RecruiterProfileUpdateForm
from .models import CandidateProfile, RecruiterProfile

from jobs.models import Job, JobApplication


# Candidate Registration
def candidate_register(request):

    if request.method == 'POST':

        form = CandidateRegistrationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Candidate registered successfully!'
            )

            return redirect('login')

    else:

        form = CandidateRegistrationForm()

    return render(
        request,
        'accounts/candidate_register.html',
        {'form': form}
    )

# Recruiter Registration
def recruiter_register(request):
    if request.method == 'POST':
        form = RecruiterRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Recruiter registered successfully!')
            return redirect('login')
    else:
        form = RecruiterRegistrationForm()

    return render(
        request,
        'accounts/recruiter_register.html',
        {'form': form}
    )


# User Login
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            if user.is_superuser:
                login(request, user)
                return redirect('admin_dashboard')

            elif CandidateProfile.objects.filter(user=user).exists():
                login(request, user)
                return redirect('candidate_dashboard')

            elif RecruiterProfile.objects.filter(user=user).exists():
                login(request, user)
                return redirect('recruiter_dashboard')

            else:
                messages.error(request, 'User profile not found.')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


# User Logout
def user_logout(request):
    logout(request)
    return redirect('home')

# Candidate Dashboard
@login_required(login_url='login')
def candidate_dashboard(request):

    applications = JobApplication.objects.filter(
        candidate=request.user
    ).select_related('job').order_by('-applied_date')

    candidate_profile = CandidateProfile.objects.filter(
        user=request.user
    ).first()

    context = {
        'applications': applications,
        'total_applications': applications.count(),
        'pending_applications': applications.filter(
            status='Pending'
        ).count(),
        'candidate_profile': candidate_profile,
    }

    return render(
        request,
        'accounts/candidate_dashboard.html',
        context
    )

# Candidate Profile
@login_required(login_url='login')
def candidate_profile(request):

    profile = get_object_or_404(
        CandidateProfile,
        user=request.user
    )

    context = {
        'profile': profile,
        'user': request.user,
    }

    return render(
        request,
        'accounts/candidate_profile.html',
        context
    )

# Edit Candidate Profile

@login_required(login_url='login')
def edit_candidate_profile(request):

    profile = get_object_or_404(
        CandidateProfile,
        user=request.user
    )

    if request.method == 'POST':

        form = CandidateProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            # Update Candidate Profile
            form.save()

            # Update Username and Email in User model
            request.user.username = form.cleaned_data['username']
            request.user.email = form.cleaned_data['email']
            request.user.save()

            messages.success(
                request,
                'Profile updated successfully!'
            )

            return redirect('candidate_profile')

    else:

        form = CandidateProfileUpdateForm(
            instance=profile,
            initial={
                'username': request.user.username,
                'email': request.user.email
            }
        )

    return render(
        request,
        'accounts/edit_candidate_profile.html',
        {'form': form}
    )


# Recruiter Dashboard
@login_required(login_url='login')
def recruiter_dashboard(request):

    if not RecruiterProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'Only recruiters can access this page.')
        return redirect('home')

    jobs = Job.objects.filter(
        recruiter=request.user
    ).order_by('-posted_date')

    applications = JobApplication.objects.filter(
        job__recruiter=request.user
    ).select_related(
        'job', 'candidate'
    ).order_by('-applied_date')

    context = {
        'jobs': jobs,
        'applications': applications,
        'total_jobs': jobs.count(),
        'total_applications': applications.count(),
        'status_choices': JobApplication.STATUS_CHOICES,
    }

    return render(
        request,
        'accounts/recruiter_dashboard.html',
        context
    )


# Admin Access Check
def is_admin(user):
    return user.is_authenticated and user.is_superuser


# Admin Dashboard
@user_passes_test(is_admin, login_url='login')
def admin_dashboard(request):

    jobs = Job.objects.annotate(
        total_applications=Count('jobapplication'),
        hired_count=Count(
            'jobapplication',
            filter=Q(jobapplication__status='Hired')
        )
    ).order_by('-posted_date')

    for job in jobs:
        job.remaining_vacancies = max(
            job.vacancies - job.hired_count, 0
        )

    context = {
        'total_candidates': CandidateProfile.objects.count(),

        'total_recruiters': RecruiterProfile.objects.count(),

        'total_jobs': Job.objects.count(),

        'active_jobs': Job.objects.filter(
            is_active=True
        ).count(),

        'total_applications': JobApplication.objects.count(),

        'active_applications': JobApplication.objects.exclude(
            status__in=['Hired', 'Rejected']
        ).count(),

        'interviews_completed': JobApplication.objects.filter(
            status='Interview Completed'
        ).count(),

        'hired_applications': JobApplication.objects.filter(
            status='Hired'
        ).count(),

        'rejected_applications': JobApplication.objects.filter(
            status='Rejected'
        ).count(),

        'jobs': jobs,
    }

    return render(
        request,
        'accounts/admin_dashboard.html',
        context
    )


# Admin - View Candidates
@user_passes_test(is_admin, login_url='login')
def manage_candidates(request):

    candidates = CandidateProfile.objects.select_related(
        'user'
    ).all().order_by('-id')

    return render(
        request,
        'accounts/manage_candidates.html',
        {'candidates': candidates}
    )


# Admin - View Recruiters
@user_passes_test(is_admin, login_url='login')
def manage_recruiters(request):

    recruiters = RecruiterProfile.objects.select_related(
        'user'
    ).all().order_by('-id')

    return render(
        request,
        'accounts/manage_recruiters.html',
        {'recruiters': recruiters}
    )


# Admin - Delete Candidate
@user_passes_test(is_admin, login_url='login')
@require_POST
def delete_candidate(request, profile_id):

    profile = get_object_or_404(
        CandidateProfile,
        id=profile_id
    )

    username = profile.user.username
    profile.user.delete()

    messages.success(
        request,
        f'Candidate {username} deleted successfully!'
    )

    return redirect('manage_candidates')


# Admin - Delete Recruiter
@user_passes_test(is_admin, login_url='login')
@require_POST
def delete_recruiter(request, profile_id):

    profile = get_object_or_404(
        RecruiterProfile,
        id=profile_id
    )

    username = profile.user.username
    profile.user.delete()

    messages.success(
        request,
        f'Recruiter {username} deleted successfully!'
    )

    return redirect('manage_recruiters')


# Admin - Manage All Applications
@user_passes_test(is_admin, login_url='login')
def manage_applications(request):

    applications = JobApplication.objects.select_related(
        'job', 'candidate'
    ).order_by('-applied_date')

    return render(
        request,
        'accounts/manage_applications.html',
        {
            'applications': applications,
            'status_choices': JobApplication.STATUS_CHOICES,
        }
    )


# Admin and Recruiter - Update Application Status
@login_required(login_url='login')
@require_POST
def update_application_status(request, application_id):

    application = get_object_or_404(
        JobApplication,
        id=application_id
    )

    # Admin can update all applications.
    # Recruiter can update only their own job applications.
    if (
        not request.user.is_superuser
        and application.job.recruiter_id != request.user.id
    ):
        messages.error(
            request,
            'You are not authorized to update this application.'
        )
        return redirect('home')

    new_status = request.POST.get('status')
    interview_date = request.POST.get('interview_date')
    interview_notes = request.POST.get('interview_notes', '')

    valid_statuses = [
        choice[0] for choice in JobApplication.STATUS_CHOICES
    ]

    if new_status in valid_statuses:

        application.status = new_status
        application.interview_date = interview_date or None
        application.interview_notes = interview_notes

        application.save()

        messages.success(
            request,
            'Application details updated successfully!'
        )

    else:
        messages.error(
            request,
            'Invalid application status.'
        )

    if request.user.is_superuser:
        return redirect('manage_applications')

    return redirect('recruiter_dashboard')


@login_required(login_url='login')
def recruiter_profile(request):

    profile = get_object_or_404(
        RecruiterProfile,
        user=request.user
    )

    context = {
        'profile': profile,
        'user': request.user,
    }

    return render(
        request,
        'accounts/recruiter_profile.html',
        context
    )


@login_required(login_url='login')
def edit_recruiter_profile(request):

    profile = get_object_or_404(
        RecruiterProfile,
        user=request.user
    )

    if request.method == 'POST':

        form = RecruiterProfileUpdateForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            # Update Recruiter Profile
            form.save()

            # Update Username and Email
            request.user.username = form.cleaned_data['username']
            request.user.email = form.cleaned_data['email']
            request.user.save()

            messages.success(
                request,
                'Company profile updated successfully!'
            )

            return redirect('recruiter_profile')

    else:

        form = RecruiterProfileUpdateForm(
            instance=profile,
            initial={
                'username': request.user.username,
                'email': request.user.email
            }
        )

    return render(
        request,
        'accounts/edit_recruiter_profile.html',
        {'form': form}
    )

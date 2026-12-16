
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Job, JobApplication
from accounts.models import CandidateProfile, RecruiterProfile


# Home Page
def home(request):
    jobs = Job.objects.filter(is_active=True).order_by('-posted_date')

    keyword = request.GET.get('keyword', '')
    location = request.GET.get('location', '')

    if keyword:
        jobs = jobs.filter(title__icontains=keyword)

    if location:
        jobs = jobs.filter(location__icontains=location)

    context = {
        'jobs': jobs,
        'keyword': keyword,
        'location': location,
    }

    return render(request, 'jobs/home.html', context)


# Job Details
def job_detail(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    already_applied = False

    if request.user.is_authenticated:
        already_applied = JobApplication.objects.filter(
            job=job,
            candidate=request.user
        ).exists()

    context = {
        'job': job,
        'already_applied': already_applied,
    }

    return render(
        request,
        'jobs/job_detail.html',
        context
    )


# Post Job
@login_required(login_url='login')
def post_job(request):
    if not RecruiterProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'Only recruiters can post jobs.')
        return redirect('home')

    if request.method == 'POST':
        job = Job(
            recruiter=request.user,
            title=request.POST.get('title'),
            company_name=request.user.recruiterprofile.company_name,
            location=request.POST.get('location'),
            job_type=request.POST.get('job_type'),
            salary=request.POST.get('salary'),
            description=request.POST.get('description'),
            requirements=request.POST.get('requirements'),
            vacancies=request.POST.get('vacancies') or 1,
        )

        job.save()

        messages.success(request, 'Job posted successfully!')
        return redirect('/accounts/recruiter/dashboard/')

    return render(request, 'jobs/post_job.html')


# Edit Job
@login_required(login_url='login')
def edit_job(request, job_id):
    if not RecruiterProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'Only recruiters can edit jobs.')
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':
        job.title = request.POST.get('title')
        job.location = request.POST.get('location')
        job.job_type = request.POST.get('job_type')
        job.salary = request.POST.get('salary')
        job.description = request.POST.get('description')
        job.requirements = request.POST.get('requirements')
        job.vacancies = request.POST.get('vacancies') or 1

        job.save()

        messages.success(request, 'Job updated successfully!')
        return redirect('/accounts/recruiter/dashboard/')

    return render(request, 'jobs/edit_job.html', {'job': job})


# Delete Job
@login_required(login_url='login')
@require_POST
def delete_job(request, job_id):
    if not RecruiterProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'Only recruiters can delete jobs.')
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    job.delete()

    messages.success(request, 'Job deleted successfully!')
    return redirect('/accounts/recruiter/dashboard/')


# Close / Reopen Job
@login_required(login_url='login')
@require_POST
def toggle_job_status(request, job_id):
    if not RecruiterProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'Only recruiters can manage jobs.')
        return redirect('home')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    job.is_active = not job.is_active
    job.save()

    if job.is_active:
        messages.success(request, 'Job reopened successfully!')
    else:
        messages.success(request, 'Job closed successfully!')

    return redirect('/accounts/recruiter/dashboard/')


# Apply for Job
@login_required(login_url='login')
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, is_active=True)

    if not CandidateProfile.objects.filter(user=request.user).exists():
        messages.error(request, 'Only candidates can apply for jobs.')
        return redirect('home')

    if JobApplication.objects.filter(
        job=job,
        candidate=request.user
    ).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', job_id=job.id)

    if request.method == 'POST':
        cover_letter = request.POST.get('cover_letter', '')

        JobApplication.objects.create(
            job=job,
            candidate=request.user,
            cover_letter=cover_letter
        )

        messages.success(request, 'Job application submitted successfully!')
        return redirect('my_applications')

    return render(request, 'jobs/apply_job.html', {'job': job})


# My Applications
@login_required(login_url='login')
def my_applications(request):
    applications = JobApplication.objects.filter(
        candidate=request.user
    ).select_related('job').order_by('-applied_date')

    return render(
        request,
        'jobs/my_applications.html',
        {'applications': applications}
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
    ).select_related('job', 'candidate').order_by('-applied_date')

    context = {
        'jobs': jobs,
        'applications': applications,
    }

    return render(
        request,
        'jobs/recruiter_dashboard.html',
        context
    )

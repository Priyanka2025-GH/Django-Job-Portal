
from django.db import models
from django.contrib.auth.models import User


class Job(models.Model):

    recruiter = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=150)
    location = models.CharField(max_length=100)

    job_type = models.CharField(max_length=50)
    salary = models.CharField(max_length=100)

    description = models.TextField()
    requirements = models.TextField()

    vacancies = models.PositiveIntegerField(default=1)

    posted_date = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class JobApplication(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Shortlisted', 'Shortlisted'),
        ('Interview Scheduled', 'Interview Scheduled'),
        ('Interview Completed', 'Interview Completed'),
        ('Hired', 'Hired'),
        ('Rejected', 'Rejected'),
    ]

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    candidate = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    applied_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    interview_date = models.DateTimeField(
        blank=True,
        null=True
    )

    interview_notes = models.TextField(blank=True)

    cover_letter = models.TextField(blank=True)

    def __str__(self):
        return self.candidate.username + " - " + self.job.title

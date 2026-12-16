
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import CandidateProfile, RecruiterProfile


# Candidate Registration Form
class CandidateRegistrationForm(UserCreationForm):

    email = forms.EmailField()
    full_name = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)
    location = forms.CharField(max_length=100)
    skills = forms.CharField(widget=forms.Textarea)
    resume = forms.FileField(required=False)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit)

        if commit:
            CandidateProfile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                phone=self.cleaned_data['phone'],
                location=self.cleaned_data['location'],
                skills=self.cleaned_data['skills'],
                resume=self.cleaned_data.get('resume')
            )

        return user


# Recruiter Registration Form
class RecruiterRegistrationForm(UserCreationForm):

    email = forms.EmailField()
    company_name = forms.CharField(max_length=150)
    company_location = forms.CharField(max_length=100)
    company_website = forms.URLField(required=False)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def save(self, commit=True):
        user = super().save(commit)

        if commit:
            RecruiterProfile.objects.create(
                user=user,
                company_name=self.cleaned_data['company_name'],
                company_location=self.cleaned_data['company_location'],
                company_website=self.cleaned_data.get('company_website', '')
            )

        return user

# Candidate Profile Update Form
class CandidateProfileUpdateForm(forms.ModelForm):

    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.order_fields([
            'full_name',
            'username',
            'email',
            'phone',
            'location',
            'skills',
            'resume'
        ])
    class Meta:
        model = CandidateProfile
        fields = [
            'full_name',
            'phone',
            'location',
            'skills',
            'resume'
        ]

        widgets = {
            'skills': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(
            username=username
        ).exclude(
            pk=self.instance.user_id
        ).exists():

            raise forms.ValidationError(
                'This username is already taken.'
            )

        return username


# Recruiter Profile Update Form
class RecruiterProfileUpdateForm(forms.ModelForm):

    username = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta:
        model = RecruiterProfile
        fields = [
            'company_name',
            'company_location',
            'company_website'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.order_fields([
            'company_name',
            'username',
            'email',
            'company_location',
            'company_website'
        ])

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(
            username=username
        ).exclude(
            pk=self.instance.user_id
        ).exists():

            raise forms.ValidationError(
                'This username is already taken.'
            )

        return username

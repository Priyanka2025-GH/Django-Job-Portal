# Django Job Portal

This project is a web-based Job Portal application developed using Python and Django. It provides a platform for candidates to explore job opportunities and apply for jobs, recruiters to post and manage job openings, and administrators to manage users and applications.

## Project Overview

The main objective of this project is to simplify the recruitment process by providing separate functionalities for Candidates, Recruiters, and Administrators.

## Features

### Candidate Features:

1. Candidate Registration and Login.
2. Candidate Dashboard.
3. View and Edit Candidate Profile.
4. Browse Available Job Opportunities.
5. View Job Details.
6. Apply for Jobs.
7. Upload Resume.
8. Track Job Application Status.
9. Change Password.
10. Forgot Password and Password Reset.

### Recruiter Features:

1. Recruiter Registration and Login.
2. Recruiter Dashboard.
3. View and Edit Recruiter Profile.
4. Post New Job Opportunities.
5. Edit and Delete Job Posts.
6. View Job Applications.
7. Manage Candidate Applications.
8. Update Application Status.
9. Manage Interview Details.
10. Change Password and Reset Password.

### Admin Features:

1. Admin Dashboard.
2. Manage Candidate Accounts.
3. Manage Recruiter Accounts.
4. Manage Job Applications.
5. Monitor User and Application Activities.

### Additional Features:

1. Role-Based User Access.
2. User Authentication and Authorization.
3. Password Reset through Email.
4. Resume Upload Functionality.
5. Separate Dashboards for Candidates, Recruiters, and Admin.
6. MySQL Database Integration.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- MySQL

## Additional Python Modules Required

- Django
- mysqlclient

## Database Used

**MySQL**

Database Name: `jobportal_db`

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Directory

```bash
cd Django-Job-Portal
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

### Step 4: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 5: Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE jobportal_db;
```

### Step 6: Update Project Settings

Open `jobportal/settings.py`.

For security reasons, the original Django SECRET_KEY and MySQL database password have been hidden in the public repository.

Before running the project:

1. Replace `HIDDEN` in the SECRET_KEY setting with your own Django secret key.
2. Replace `HIDDEN` in the MySQL PASSWORD setting with your own MySQL password.
3. Verify your database name, username, host, and port.
4. Save the changes.

**Note:** Use your own credentials. Do not share your secret key or database password publicly.

## Usage

Run the following commands from the project root directory:

```bash
python manage.py makemigrations

python manage.py migrate

python manage.py runserver
```

In your web browser, enter the following address:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Project Structure

```text
Django-Job-Portal/
│
├── accounts/
├── jobs/
├── jobportal/
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```
## Screenshots

### Candidate Dashboard
<img width="960" height="540" alt="image" src="https://github.com/user-attachments/assets/c2691c6f-5e2e-4c00-a682-e26908055e4c" />

### Recruiter Dashboard
<img width="960" height="540" alt="image" src="https://github.com/user-attachments/assets/17eac1e0-4183-4b90-965a-8c4f46904197" />

## Learning Outcomes

Through this project, I gained practical knowledge of:

- Python and Django Web Development.
- Django Models, Views, and URL Routing.
- MySQL Database Connectivity.
- CRUD Operations.
- User Authentication and Authorization.
- Database Migrations.
- Building Role-Based Web Applications.
- Frontend and Backend Integration.

## Future Enhancements

- AI-Based Job Recommendations.
- AI-Based Resume Analysis.
- Automated Candidate-Job Matching.
- Email Notifications for Application Updates.
- Advanced Job Search and Filtering.

## Author

**Priyanka Tarwade**

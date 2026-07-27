# JobPortal

A lightweight, clean, and robust Django-based web application designed to connect employers and job seekers. 

---

## 🚀 Features

### 👤 Custom Authentication & User Roles
- Utilizes a custom user model ([CustomUser](file:///c:/Users/yashp/OneDrive/Desktop/JobPortal/jobportal/accounts/models.py)) allowing users to sign up under one of two roles:
  - **Employer**: Can post jobs, edit/delete their own jobs, and view a list of job seekers who applied.
  - **Job Seeker**: Can explore available jobs, view details, apply to jobs, and track their applications.

### 💼 Job Management (CRUD)
- **Explore Jobs**: A complete list of all active job openings posted across the platform.
- **Detailed View**: Detailed description of each job listing, including salary, location, and application buttons.
- **Job Creation**: Simple form for employers to submit new opportunities.
- **Job Modification & Deletion**: Protected endpoints allowing only the creator of the job post to edit or remove it.

### 📄 Application Lifecycle
- Job seekers can apply to roles with a single click.
- Prevent duplicate applications automatically.
- Seeker application dashboard showing all submitted roles.
- Employer dashboard showing applicant counts for each posting.

---

## 🛠️ Tech Stack
- **Framework**: Django
- **Language**: Python
- **Database**: SQLite3
- **Styling**: Standard unstyled semantic HTML (ready for custom CSS framework integrations like Tailwind, Bootstrap, or custom styles).

---

## 📂 Project Structure

```text
JobPortal/
│
├── env_jobportal/               # Python Virtual Environment
└── jobportal/                   # Django Project Root
    ├── manage.py                # Django CLI Utility
    ├── db.sqlite3               # SQLite Database
    │
    ├── jobportal/               # Main Configuration App
    │   ├── settings.py          # App settings & configurations
    │   └── urls.py              # Root URL Routing
    │
    ├── accounts/                # User authentication app
    │   ├── models.py            # CustomUser model
    │   ├── forms.py             # CustomCreationForm registration form
    │   ├── views.py             # Signup and registration views
    │   └── templates/accounts/  # Signup and Login templates
    │
    └── jobs/                    # Job posting and tracking app
        ├── models.py            # Job and Application models
        ├── form.py              # Job creation form
        ├── views.py             # CRUD and list views
        ├── urls.py              # Job app routing
        └── templates/jobs/      # Job-related templates (base, list, detail, etc.)
```

---

## 💻 Setup and Installation

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd JobPortal
```

### 2. Activate the Virtual Environment
On Windows:
```powershell
env_jobportal\Scripts\activate
```
On macOS/Linux:
```bash
source env_jobportal/bin/activate
```

### 3. Run Database Migrations
Create the database tables according to the models:
```bash
python jobportal/manage.py migrate
```

### 4. Create a Superuser (Optional)
To access the Django Admin Console:
```bash
python jobportal/manage.py createsuperuser
```

### 5. Run the Local Server
```bash
python jobportal/manage.py runserver
```
Visit the site locally at: `http://127.0.5.1:8000/`

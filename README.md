
# CMED Tutoring Hub

A web-based tutoring management system developed for Central Michigan University.

## Features

- Student Portal
- Tutor Portal
- Admin Portal
- Tutor availability management
- Tutoring session requests
- Student and tutor feedback
- PDF report generation

## Technologies

- Python
- Streamlit
- MySQL / MariaDB
- SQL
- HTML and CSS

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CMED-Tutoring-Hub1
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate it

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install packages

```bash
pip install -r requirements.txt
```

### 5. Configure database credentials

Create a `.env` file in the project root using `.env.example` as a template.

Enter your authorized CMU MariaDB credentials.

### 6. Connect to CMU VPN

Open FortiClient and connect to the CMU VPN before starting the application.

### 7. Run the application

```bash
python -m streamlit run streamlit_app.py
```

Open http://localhost:8503 in your browser.

## Database Access

Each user must have authorized access to the CMU MariaDB server and connect through FortiClient VPN.

## Project

CMED Tutoring Hub – BIS698

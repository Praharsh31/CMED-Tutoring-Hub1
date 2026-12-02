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
git clone https://github.com/Praharsh31/CMED-Tutoring-Hub1.git
cd CMED-Tutoring-Hub1
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install required packages

```bash
pip install -r requirements.txt
```

### 5. Configure database credentials

Create a `.env` file inside the `backend` folder.

Use the values in the root `.env.example` as a template and enter your own authorized CMU MariaDB credentials.

### 6. Connect to CMU VPN

Open FortiClient and connect to the CMU VPN before accessing the university database.

### 7. Run the application

```bash
python -m streamlit run streamlit_app.py --server.port 8503
```

Open the application in your browser:

http://localhost:8503

## Database Access

Each user must have authorized access to the CMU MariaDB server and connect through FortiClient VPN.

## Project

CMED Tutoring Hub – BIS698

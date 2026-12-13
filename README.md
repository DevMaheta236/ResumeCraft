# ResumeCraft

ResumeCraft is a web application for building professional resumes online. It is built with **Python (Django)** and uses **MySQL** as its database.

> Edit the Features and Screenshots sections below so they match what your project actually does.

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation and Setup](#installation-and-setup)
- [Environment Variables](#environment-variables)
- [Running the Project](#running-the-project)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## Features

- User registration and login
- Create, edit, and delete resumes
- Add personal details, education, skills, projects, and work experience
- Choose from resume templates
- Preview and download the resume (for example, as PDF)
- Admin panel to manage users and data
- Responsive design that works on desktop and mobile

---

## Tech Stack

| Layer      | Technology                    |
|------------|-------------------------------|
| Backend    | Python, Django                |
| Database   | MySQL                         |
| Frontend   | HTML, CSS, JavaScript         |
| Config     | python-decouple (`.env` file) |

---

## Project Structure

```
ResumeCraft/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── ResumeCraft/          # Project settings (settings.py, urls.py, wsgi.py)
├── <your_app>/           # Django app(s): models, views, templates
├── static/               # CSS, JS, images
└── templates/            # HTML templates
```

> Update the names above to match your actual folders.

---

## Prerequisites

Make sure you have these installed:

- [Python 3.10+](https://www.python.org/downloads/)
- [MySQL Server](https://dev.mysql.com/downloads/) (or WAMP / XAMPP, which include MySQL)
- [Git](https://git-scm.com/downloads)

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/DevMaheta236/ResumeCraft.git
cd ResumeCraft
```

### 2. Create and activate a virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the MySQL database

Open MySQL (or phpMyAdmin) and run:

```sql
CREATE DATABASE resume_craft CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 5. Set up environment variables

Copy the example file and fill in your values:

**Windows:**
```bash
copy .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Then open `.env` and enter your details (see the next section).

### 6. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an admin user (optional)

```bash
python manage.py createsuperuser
```

---

## Environment Variables

Create a `.env` file in the project root (the same folder as `manage.py`):

```
SECRET_KEY=your-secret-key-here
DB_NAME=resume_craft
DB_USER=root
DB_PASSWORD=your-password-here
DB_HOST=localhost
DB_PORT=3306
```

| Variable      | Description                                                    |
|---------------|----------------------------------------------------------------|
| `SECRET_KEY`  | Django secret key. Generate one with the command below.        |
| `DB_NAME`     | Name of your MySQL database                                    |
| `DB_USER`     | MySQL username (usually `root` locally)                        |
| `DB_PASSWORD` | MySQL password. Leave it empty if your local MySQL has none.   |
| `DB_HOST`     | Database host (usually `localhost`)                            |
| `DB_PORT`     | Database port (default `3306`)                                 |

To generate a new secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

> **Never commit your `.env` file.** It is already listed in `.gitignore`.

---

## Running the Project

```bash
python manage.py runserver
```

Open your browser and visit:

- App: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

---

## Screenshots

Add your screenshots to a `screenshots/` folder and reference them here:

```
![Home Page](screenshots/home.png)
![Resume Builder](screenshots/builder.png)
![Resume Preview](screenshots/preview.png)
```

---

## Future Improvements

- More resume templates
- Download in multiple formats (PDF, DOCX)
- Resume sharing via public link
- Email verification and password reset
- Deployment on a cloud platform

---

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Author

**Dev Maheta**
GitHub: [@DevMaheta236](https://github.com/DevMaheta236)

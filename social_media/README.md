# DJA02 - Advanced Social Media Application

A Django-based social media app with post filtering and search functionality.

## Features

- **User Management**: Register, login, logout with Django's built-in auth
- **Post Management**: Create, edit, delete posts with optional image uploads
- **Global Feed**: View all users' posts with sorting and filtering
- **Profile Pages**: View any user's posts at `/profile/<username>/`
- **Filtering & Search**:
  - Filter by date (newest / oldest)
  - Filter by media type (all / images only / text only)
  - Filter by author username
  - Keyword search across post content

---

## Setup Instructions

### 1. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run migrations

```bash
python manage.py migrate
```

### 4. (Optional) Create a superuser for admin access

```bash
python manage.py createsuperuser
```

### 5. Start the development server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000** in your browser.

---

## URL Reference

| URL | Description |
|-----|-------------|
| `/` | Global feed (all posts) |
| `/profile/` | Logged-in user's profile |
| `/profile/<username>/` | Any user's public profile |
| `/post/create/` | Create a new post |
| `/post/<id>/edit/` | Edit a post (owner only) |
| `/post/<id>/delete/` | Delete a post (owner only) |
| `/accounts/login/` | Login page |
| `/accounts/logout/` | Logout |
| `/accounts/register/` | Register page |
| `/admin/` | Django admin panel |

---

## Project Structure

```
social_media/
├── manage.py
├── requirements.txt
├── README.md
├── social_media/          # Project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── posts/                 # Posts app
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── accounts/              # Auth app
│   ├── views.py
│   └── urls.py
├── templates/
│   ├── base.html
│   ├── registration/
│   │   ├── login.html
│   │   └── register.html
│   └── posts/
│       ├── home.html
│       ├── profile.html
│       ├── post_form.html
│       ├── post_confirm_delete.html
│       ├── post_card.html
│       └── filter_panel.html
└── media/                 # Uploaded images (auto-created)
```

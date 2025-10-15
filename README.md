# Login System (Django)

A minimal login system built with Django using a custom `UserDetails` model and complete JSON CRUD APIs.

- **Project:** `login_system`
- **App:** `loginify`
- **Model:** `UserDetails (username [PK], email [unique], password [≤ 12], blank=True)`
- **Features:** signup → login → success, admin panel, and user CRUD APIs
- **Note:** Django projects cannot contain spaces; using `login_system` instead of "Login System".

---

## Assignment Tasks Completed (1-5)

### 1. Project Setup & Environment
- Virtual environment created and Django installed.
- Project `login_system` and app `loginify` configured with proper URLs and settings.

### 2. Basic Views and Routing
- Verified setup using a home endpoint that returns "Hello, world!".

### 3. Model, Templates, Signup/Login Flow
- Created `UserDetails` model with validation and templates for `signup`, `login`, and `success`.
- Form validation and user authentication handled in views.

### 4. Admin and ORM Operations
- Registered `UserDetails` in admin and tested CRUD from shell and admin UI.

### 5. API Implementation (CRUD)
- Built and tested user APIs for list, get, update, and delete via JSON responses.
- Verified all endpoints in Postman and curl.

> The project follows class-session concepts (Sessions 2-8): Django models, templates, forms, sessions, and CRUD via ORM.

---

## Quickstart

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
# Visit http://127.0.0.1:8000/
# Routes: /signup, /login, /success, /admin
```

## CRUD API (Postman or curl)

**List all users**
```bash
curl "http://127.0.0.1:8000/api/users/"
```

**Get user by email** (Encode @ as %40 in curl)
```bash
curl "http://127.0.0.1:8000/api/users/alice%40example.com/"
```

**Update user** (POST form-data)
```bash
curl -X POST -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=Alice2&password=secret" \
  "http://127.0.0.1:8000/api/users/alice%40example.com/update/"
```

**Delete user**
```bash
curl -X DELETE "http://127.0.0.1:8000/api/users/alice%40example.com/delete/"
```

## Demonstration Screenshots

- **Signup Flow:** `/signup` → redirects to `/login`
- **Login and Success:** `/login` → `/success`
- **Admin Panel:** `/admin` showing UserDetails model
- **Postman CRUD Responses:** List / Get / Update / Delete

## Screenshots

### Web Application Pages

**Home Page:**
![Home Page](images/home.png)

**Signup Page:**
![Signup Form](images/signup.png)

**Login Page:**
![Login Form](images/login.png)

**Success Page After Login:**
![Success Page](images/success.png)

### Admin Panel

**Admin Login:**
![Admin Login](images/admin-login.png)

**Admin Dashboard:**
![Admin Dashboard](images/admin-dashboard.png)

### API Testing

**GET All Users:**
![API Get User](images/api-get-user.png)

---

## GitHub Setup

```bash
git init
git add .
git commit -m "Login system: tasks 1-5 completed"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

All functionalities were tested locally on macOS and verified through the browser, admin panel, and Postman.

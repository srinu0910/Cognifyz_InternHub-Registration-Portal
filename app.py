# ============================================================
#  app.py  –  Task 2: Registration App (Flask)
#  Author : Internship Project
#  Stack  : Python 3 + Flask, no database, in-memory list
# ============================================================

import re
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__, template_folder=str(BASE_DIR), static_folder=str(BASE_DIR))
# secret key is required for flash messages
app.secret_key = "internship_secret_key_2024"

# ── Temporary in-memory storage (replaces a database) ──────
users = []          # list of dicts, grows while server is running


# ── Helper: simple validators ───────────────────────────────

def is_valid_email(email: str) -> bool:
    """Return True if email matches a basic RFC pattern."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return bool(re.match(pattern, email.strip()))


def is_valid_phone(phone: str) -> bool:
    """Return True if phone contains exactly 10 digits."""
    digits = re.sub(r'\D', '', phone)
    return len(digits) == 10


def email_exists(email: str) -> bool:
    """Return True if email is already registered."""
    return any(u['email'].lower() == email.strip().lower() for u in users)


# ── Routes ──────────────────────────────────────────────────

@app.route('/')
def home():
    """Home / landing page."""
    return render_template('index.html', total_users=len(users))


@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    GET  → show blank registration form.
    POST → validate input; on success store user and redirect.
    """
    if request.method == 'GET':
        return render_template('index.html', show_form=True, total_users=len(users))

    # ── Collect form data ────────────────────────────────────
    name       = request.form.get('name', '').strip()
    email      = request.form.get('email', '').strip()
    phone      = request.form.get('phone', '').strip()
    age        = request.form.get('age', '').strip()
    gender     = request.form.get('gender', '').strip()
    country    = request.form.get('country', '').strip()
    city       = request.form.get('city', '').strip()
    password   = request.form.get('password', '')
    confirm_pw = request.form.get('confirm_password', '')
    skills     = request.form.getlist('skills')          # list of checked values
    department = request.form.get('department', '').strip()
    comments   = request.form.get('comments', '').strip()
    terms      = request.form.get('terms')               # "on" or None

    # ── Server-side validation ───────────────────────────────
    errors = []

    # Required text fields
    for field_name, value in [
        ('Full Name', name),
        ('Email', email),
        ('Phone', phone),
        ('Age', age),
        ('Gender', gender),
        ('Country', country),
        ('City', city),
        ('Password', password),
        ('Department', department),
    ]:
        if not value:
            errors.append(f"{field_name} is required.")

    # Email format
    if email and not is_valid_email(email):
        errors.append("Email address format is invalid.")

    # Duplicate email
    if email and is_valid_email(email) and email_exists(email):
        errors.append("This email is already registered.")

    # Phone – 10 digits
    if phone and not is_valid_phone(phone):
        errors.append("Phone number must contain exactly 10 digits.")

    # Age – 18 to 60
    if age:
        try:
            age_int = int(age)
            if not (18 <= age_int <= 60):
                errors.append("Age must be between 18 and 60.")
        except ValueError:
            errors.append("Age must be a valid number.")

    # Password length
    if password and len(password) < 8:
        errors.append("Password must be at least 8 characters.")

    # Password match
    if password and confirm_pw and password != confirm_pw:
        errors.append("Passwords do not match.")

    # Terms
    if not terms:
        errors.append("You must accept the Terms and Conditions.")

    # ── If errors, re-render form with messages ──────────────
    if errors:
        return render_template(
            'index.html',
            show_form=True,
            errors=errors,
            form_data=request.form,   # keep user input in the form
            total_users=len(users)
        )

    # ── All good → store user ────────────────────────────────
    user_record = {
        "name"      : name,
        "email"     : email,
        "phone"     : phone,
        "age"       : age,
        "gender"    : gender,
        "country"   : country,
        "city"      : city,
        "department": department,
        "skills"    : ', '.join(skills) if skills else 'None',
        "comments"  : comments,
    }
    users.append(user_record)

    return render_template('success.html', user=user_record)


@app.route('/users')
def user_list():
    """Display all registered users in a table."""
    return render_template('user.html', users=users)


# ── Entry point ──────────────────────────────────────────────
if __name__ == '__main__':
    # debug=True for development; set to False in production
    app.run(debug=True, port=5000)

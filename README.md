# 🚀 InternHub Registration Portal
### Internship Project – Task 2: Inline Styles, Basic Interaction & Server-Side Validation

---

## 📌 Project Description

A full-stack web application built with **Python Flask** and **HTML5** that demonstrates:

- HTML forms with semantic markup
- **Inline CSS** for all styling (no external `.css` files)
- **Inline JavaScript** for client-side validation (no external `.js` files)
- **Flask server-side validation** (duplicate email check, format validation, etc.)
- **Temporary in-memory storage** using a Python list (no database)
- A responsive, modern UI with gradient backgrounds, animated cards, and smooth interactions

---

## ✨ Features

| Feature | Description |
|---|---|
| 🏠 Home Page | Attractive landing page with hero section, stats, and feature cards |
| 📝 Registration Form | 12 input fields with inline CSS styling |
| ✅ Client-Side Validation | Instant feedback using inline JavaScript before server submission |
| 🔒 Server-Side Validation | Flask re-validates everything — duplicate email, formats, required fields |
| 💾 Temporary Storage | Users stored in a Python list (`users = []`) — no database |
| 👥 User List Page | Bootstrap table at `/users` with live search |
| 🔑 Password Strength | Live strength indicator (Weak / Fair / Good / Strong) |
| 👁️ Show/Hide Password | Toggle button on both password fields |
| 🔢 Character Counter | Live counter for the comments textarea (max 300) |
| 🎉 Success Animation | Confetti + animated SVG checkmark on successful registration |
| 📱 Responsive Layout | Works on mobile, tablet, and desktop |

---

## 🛠️ Technologies Used

- **Python 3.8+**
- **Flask** (micro web framework)
- **Jinja2** (templating, built into Flask)
- **Bootstrap 5** (CDN – optional UI grid)
- **Bootstrap Icons** (CDN)
- **Google Fonts – Poppins** (CDN)
- **HTML5**
- **Inline CSS** (no `.css` files)
- **Inline JavaScript** (no `.js` files)

---

## 📁 Project Structure

```
project/
│
├── app.py                  ← Flask application & routes
│
├── templates/
│   ├── index.html          ← Home page + registration form
│   ├── success.html        ← Success page with confetti animation
│   └── users.html          ← User list with Bootstrap table
│
└── README.md               ← This file
```

---

## ⚙️ Installation

### 1. Prerequisites

Make sure you have **Python 3.8 or later** installed.

Check your Python version:
```bash
python --version
# or
python3 --version
```

### 2. Create a virtual environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Flask

```bash
pip install flask
```

---

## ▶️ How to Run

1. **Navigate** into the project folder:
   ```bash
   cd project
   ```

2. **Run the Flask development server:**
   ```bash
   python app.py
   ```
   You should see:
   ```
   * Running on http://127.0.0.1:5000
   * Debug mode: on
   ```

3. **Open your browser** and visit:
   - **Home Page:** `http://127.0.0.1:5000/`
   - **Register:** `http://127.0.0.1:5000/register`
   - **User List:** `http://127.0.0.1:5000/users`

> ⚠️ **Note:** All registered users are stored in RAM. They will be lost when you stop the Flask server.

---

## 🔍 Validation Rules

### Client-Side (JavaScript)
| Field | Rule |
|---|---|
| Full Name | Required |
| Email | Required + valid format (`user@domain.com`) |
| Phone | Required + exactly 10 digits |
| Age | Required + between 18 and 60 |
| Gender | Required (must select one) |
| Country | Required |
| City | Required |
| Password | Required + minimum 8 characters |
| Confirm Password | Must match password |
| Department | Required |
| Terms | Must be checked |

### Server-Side (Flask)
All of the above, plus:
- **Duplicate email** – rejects if the same email is already in `users` list
- Returns inline error messages rendered in the Jinja2 template

---

## 📡 Flask Routes

| Route | Method | Description |
|---|---|---|
| `/` | GET | Home page with hero section |
| `/register` | GET | Open registration form |
| `/register` | POST | Validate & store user, redirect to success |
| `/users` | GET | Display all registered users in a table |

---

## 🗄️ Data Storage

Users are stored in a module-level Python list inside `app.py`:

```python
users = []
```

Each entry is a dictionary:
```python
{
    "name":       "John Doe",
    "email":      "john@example.com",
    "phone":      "9876543210",
    "age":        "25",
    "gender":     "Male",
    "country":    "India",
    "city":       "Mumbai",
    "department": "Engineering",
    "skills":     "Python, Flask, HTML/CSS",
    "comments":   "Excited to join!"
}
```

---

## 📸 Screenshots

> _(Add screenshots of Home Page, Registration Form, Success Page, and Users List here)_

| Page | Screenshot |
|---|---|
| Home / Hero | `screenshots/home.png` |
| Registration Form | `screenshots/register.png` |
| Validation Errors | `screenshots/errors.png` |
| Success Page | `screenshots/success.png` |
| Users List | `screenshots/users.png` |

---

## 👨‍💻 Author

Internship Project · Task 2
Built with Flask, HTML5, Inline CSS, and Inline JavaScript.

# 🧠 Online Learning System

A **role-based learning platform** built with **Django** that allows:
- Students to enroll in courses & access lessons
- Instructors to manage content & grade assignments
- Admins & Employees to oversee the system

This project demonstrates role-based dashboards, course management, and assignment workflows. 🚀

---

## ✨ Features

### 👩‍🎓 Students
- Browse and enroll in courses
- View lessons and learning content
- Submit assignments & view grades
- Post/read course reviews

### 👨‍🏫 Instructors
- Create and manage courses & lessons
- Upload lesson content (videos, documents)
- Create and grade assignments
- View enrolled students

### 🧑‍💼 Admins / Employees
- Manage all users, courses, and categories
- Oversee system data and roles
- Access full dashboards

---

## 🖼 Screenshots

<table>
<tr>
<td align="center"><b>Login</b><br>
<img src="screenshots/login.png" width="500"></td>
<td align="center"><b>Student Dashboard</b><br>
<img src="screenshots/studentdashboard.png" width="500"></td>
</tr>
<tr>
<td align="center"><b>Instructor Dashboard</b><br>
<img src="screenshots/teacherdashboard.png" width="500"></td>
<td align="center"><b>Employee Dashboard</b><br>
<img src="screenshots/Employeedashboard.png" width="500"></td>
</tr>
<tr>
<td align="center"><b>Lesson View</b><br>
<img src="screenshots/lessonview.png" width="500"></td>
</tr>
</table>

---

## 🔑 Demo Accounts

| Role       | Username   | Password     |
|------------|------------|--------------|
| Student    | `sal`     | `12345678okay` |
| Instructor | `TeacherA` |  12345678okay      |
| Employee   | `mainadmin`   |  12345678okay      |
| Admin      | `admin`    | `123456`     |

---

## ⚙️ Setup Instructions

```bash
# 1. Clone the Repository
git clone https://github.com/Sal271/Online_learning_System.git
cd Online_learning_System

# 2. Create a Virtual Environment
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Apply Migrations
python manage.py migrate

# 5. Run Development Server
python manage.py runserver


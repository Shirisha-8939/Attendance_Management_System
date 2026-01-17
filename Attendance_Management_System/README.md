# Attendance Management System

A **Tkinter and MySQL based Attendance Management System** designed as a **mini project** for college.  
Admins and Faculty can efficiently manage student attendance with a professional GUI.

---

## **Project Overview**

This system helps manage attendance records of students. It supports:

- **Role-based login**: Admin or Faculty  
- **Adding students** (Admin only)  
- **Marking attendance** for a selected date  
- **Viewing attendance reports** in a table with total days, present days, and percentage  

All data is stored securely in a **MySQL database**.

---

## **Features**

1. **Role-based Login**  
   - Admin: Can add students and mark attendance  
   - Faculty: Can only mark attendance  

2. **Add Students** (Admin only)  
   - Add new students with Roll Number & Name  

3. **Mark Attendance**  
   - Select any date using a **date picker**  
   - Mark each student as **Present** or **Absent**  
   - Automatically updates existing attendance records if already marked  

4. **View Attendance Reports**  
   - Enter Roll Number to view student’s attendance  
   - Displays **table format** with date and status  
   - Shows total days, present days, and attendance percentage  

5. **Professional GUI**  
   - Color-coded buttons and headers  
   - Clean layout suitable for presentation  

---

## **Login Credentials**

| Username | Password  | Role   |
|----------|-----------|--------|
| admin    | admin123  | Admin  |
| faculty  | faculty123| Faculty|

---

## **Installation & Setup**

### 1. Install Python 3.x  
Download from [https://www.python.org/downloads/](https://www.python.org/downloads/)

### 2. Install Required Libraries

```bash
pip install mysql-connector-python tkcalendar

3. Set up MySQL Database

Install MySQL from https://dev.mysql.com/downloads/mysql/
Open MySQL Command Line or MySQL Workbench
Run the following command to create the database:

Sql

CREATE DATABASE attendance_system;
The tables (students, attendance, users) are automatically created when you first run the Python script.

4. Update Python Script with MySQL Credentials

In attendance_system.py, update:

db = mysql.connector.connect(
    host="localhost",
    user="root",             # Your MySQL username
    password="YOUR_PASSWORD", # Your MySQL password
    database="attendance_system"
)

5. Run the Application

python attendance_system.py

The GUI will open and connect to the database
Login using the credentials above to start using the system

## Screenshots

### 1. Login Screen
![Login Screen](Screenshots/login.png)

### 2. Add Student
![Add Student](Screenshots/add_student.png)

### 3. Mark Attendance
![Mark Attendance](Screenshots/mark_attendance.png)

### 4. View Attendance
![View Attendance](Screenshots/view_attendance.png)


Folder Structure

Attendance-Management-System/
├── attendance_system.py   # Main Python script
├── README.md              # This file
└── Screenshots/           # Optional: GUI Screenshots
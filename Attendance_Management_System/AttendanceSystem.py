# ========================= IMPORTS =========================
import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import ttk  # For table formatting
from datetime import date
from tkcalendar import DateEntry

# ========================= DATABASE CONNECTION =========================
db = mysql.connector.connect(
    host="localhost",
    user="root",              # replace with your MySQL username
    password="3889", # replace with your MySQL password
    database="attendance_system",
    auth_plugin="mysql_native_password"
)
cursor = db.cursor(buffered=True)  # important fix for multiple queries

# ========================= CREATE TABLES =========================
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    roll_no VARCHAR(20) PRIMARY KEY,
    name VARCHAR(50)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    roll_no VARCHAR(20),
    date DATE,
    status VARCHAR(10),
    FOREIGN KEY (roll_no) REFERENCES students(roll_no)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(50),
    role VARCHAR(10)
)
""")

# ========================= ADD SAMPLE USERS =========================
cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin','admin123','Admin') ON DUPLICATE KEY UPDATE password='admin123', role='Admin'")
cursor.execute("INSERT INTO users (username, password, role) VALUES ('faculty','faculty123','Faculty') ON DUPLICATE KEY UPDATE password='faculty123', role='Faculty'")
db.commit()

# ========================= TKINTER MAIN WINDOW =========================
root = Tk()
root.title("Smart Attendance Management System")
root.geometry("800x700")
root.configure(bg="#f5f5f5")

current_user = None
current_role = None

# ========================= UTILITY FUNCTION =========================
def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

# ========================= LOGIN FUNCTION =========================
def login():
    global current_user, current_role
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if not username or not password:
        messagebox.showwarning("Input Error", "Enter both fields")
        return

    cursor.execute("SELECT role FROM users WHERE username=%s AND password=%s", (username, password))
    result = cursor.fetchone()

    if result:
        current_user = username
        current_role = result[0]
        messagebox.showinfo("Success", f"Logged in as {current_role}")
        login_frame.pack_forget()
        main_gui()
    else:
        messagebox.showerror("Error", "Invalid credentials")

# ========================= LOGIN GUI =========================
login_frame = Frame(root, bg="#f5f5f5")
login_frame.pack(pady=100)

Label(login_frame, text="Login", font=("Arial", 22, "bold"), bg="#f5f5f5").pack(pady=10)
Label(login_frame, text="Username", font=("Arial", 12), bg="#f5f5f5").pack()
username_entry = Entry(login_frame, font=("Arial", 12))
username_entry.pack(pady=5)
Label(login_frame, text="Password", font=("Arial", 12), bg="#f5f5f5").pack()
password_entry = Entry(login_frame, show="*", font=("Arial", 12))
password_entry.pack(pady=5)
Button(login_frame, text="Login", command=login, bg="#1f77b4", fg="white", font=("Arial", 12), width=15).pack(pady=15)

# ========================= MAIN GUI =========================
def main_gui():
    main_frame = Frame(root, bg="#f5f5f5")
    main_frame.pack(pady=10, fill=BOTH, expand=True)

    tab_frame = Frame(main_frame, bg="#f5f5f5")
    tab_frame.pack(pady=5)

    content_frame = Frame(main_frame, bg="#f5f5f5")
    content_frame.pack(pady=10, fill=BOTH, expand=True)

    # ---------------- ADD STUDENT ----------------
    def add_student_tab():
        clear_frame(content_frame)
        Label(content_frame, text="Add New Student", font=("Arial", 16, "bold"), bg="#f5f5f5").pack(pady=10)
        Label(content_frame, text="Roll Number", font=("Arial", 12), bg="#f5f5f5").pack()
        roll_entry = Entry(content_frame, font=("Arial", 12))
        roll_entry.pack()
        Label(content_frame, text="Student Name", font=("Arial", 12), bg="#f5f5f5").pack()
        name_entry = Entry(content_frame, font=("Arial", 12))
        name_entry.pack(pady=5)

        def add_student():
            roll = roll_entry.get().strip()
            name = name_entry.get().strip()
            if not roll or not name:
                messagebox.showwarning("Error", "All fields required")
                return
            cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Student already exists")
                return
            cursor.execute("INSERT INTO students (roll_no, name) VALUES (%s, %s)", (roll, name))
            db.commit()
            messagebox.showinfo("Success", "Student Added Successfully")
            roll_entry.delete(0, END)
            name_entry.delete(0, END)

        Button(content_frame, text="Add Student", command=add_student, bg="#28a745", fg="white", font=("Arial", 12), width=15).pack(pady=10)

    # ---------------- MARK ATTENDANCE ----------------
    def mark_attendance_tab():
        clear_frame(content_frame)
        Label(content_frame, text="Mark Attendance", font=("Arial", 16, "bold"), bg="#f5f5f5").pack(pady=10)

        # Date selector
        Label(content_frame, text="Select Date", font=("Arial", 12), bg="#f5f5f5").pack()
        date_entry = DateEntry(content_frame, width=12, background='darkblue',
                               foreground='white', borderwidth=2, year=date.today().year,
                               month=date.today().month, day=date.today().day, date_pattern='yyyy-mm-dd', font=("Arial",12))
        date_entry.pack(pady=5)

        attendance_vars = {}
        cursor.execute("SELECT roll_no, name FROM students")
        students = cursor.fetchall()
        if not students:
            Label(content_frame, text="No students added yet!", font=("Arial",12), fg="red", bg="#f5f5f5").pack(pady=10)
            return

        for roll, name in students:
            frame = Frame(content_frame, bg="#f5f5f5")
            frame.pack(pady=2, fill=X)
            Label(frame, text=f"{roll} - {name}", width=25, anchor='w', font=("Arial", 12), bg="#f5f5f5").pack(side=LEFT, padx=5)
            var = StringVar(value="Present")
            attendance_vars[roll] = var
            OptionMenu(frame, var, "Present", "Absent").pack(side=LEFT)

        def submit_attendance():
            selected_date = date_entry.get_date().strftime('%Y-%m-%d')
            for roll, var in attendance_vars.items():
                status = var.get()
                cursor.execute("SELECT * FROM attendance WHERE roll_no=%s AND date=%s", (roll, selected_date))
                if cursor.fetchone():
                    cursor.execute("UPDATE attendance SET status=%s WHERE roll_no=%s AND date=%s",
                                   (status, roll, selected_date))
                else:
                    cursor.execute("INSERT INTO attendance (roll_no, date, status) VALUES (%s, %s, %s)",
                                   (roll, selected_date, status))
            db.commit()
            messagebox.showinfo("Success", f"Attendance marked for {selected_date}!")

        Button(content_frame, text="Submit Attendance", command=submit_attendance, bg="#1f77b4", fg="white", font=("Arial",12), width=15).pack(pady=10)

    # ---------------- VIEW ATTENDANCE ----------------
    def view_attendance_tab():
        clear_frame(content_frame)
        Label(content_frame, text="View Attendance Report", font=("Arial", 16, "bold"), bg="#f5f5f5").pack(pady=10)
        Label(content_frame, text="Enter Roll Number", font=("Arial", 12), bg="#f5f5f5").pack()
        roll_entry = Entry(content_frame, font=("Arial",12))
        roll_entry.pack(pady=5)

        # Treeview table for report
        tree = ttk.Treeview(content_frame, columns=("Date","Status"), show="headings", height=15)
        tree.heading("Date", text="Date")
        tree.heading("Status", text="Status")
        tree.column("Date", width=120, anchor=CENTER)
        tree.column("Status", width=100, anchor=CENTER)
        tree.pack(pady=10)

        # Label for percentage
        perc_label = Label(content_frame, text="", font=("Arial",12), bg="#f5f5f5")
        perc_label.pack(pady=5)

        def view_report():
            for row in tree.get_children():
                tree.delete(row)
            perc_label.config(text="")
            roll = roll_entry.get().strip()
            if not roll:
                messagebox.showerror("Error", "Enter Roll Number")
                return
            cursor.execute("SELECT name FROM students WHERE roll_no=%s", (roll,))
            student = cursor.fetchone()
            if not student:
                messagebox.showerror("Error", "Student not found")
                return
            name = student[0]
            cursor.execute("SELECT date, status FROM attendance WHERE roll_no=%s ORDER BY date", (roll,))
            records = cursor.fetchall()
            if not records:
                messagebox.showinfo("Info", f"No attendance recorded for {name}")
                return
            total_days = len(records)
            present_days = sum(1 for r in records if r[1]=="Present")
            percentage = (present_days/total_days)*100
            for r in records:
                tree.insert("", END, values=(r[0], r[1]))
            perc_label.config(text=f"Total Days: {total_days} | Present: {present_days} | Percentage: {percentage:.2f}%")

        Button(content_frame, text="View Report", command=view_report, bg="#6f42c1", fg="white", font=("Arial",12), width=15).pack(pady=5)

    # ---------------- TAB BUTTONS ----------------
    tab_frame = Frame(main_frame, bg="#f5f5f5")
    tab_frame.pack(pady=5)

    if current_role=="Admin":
        Button(tab_frame, text="Add Student", width=15, command=add_student_tab, bg="#28a745", fg="white", font=("Arial",12)).pack(side=LEFT, padx=5)
    Button(tab_frame, text="Mark Attendance", width=15, command=mark_attendance_tab, bg="#1f77b4", fg="white", font=("Arial",12)).pack(side=LEFT, padx=5)
    Button(tab_frame, text="View Attendance", width=15, command=view_attendance_tab, bg="#6f42c1", fg="white", font=("Arial",12)).pack(side=LEFT, padx=5)

# ========================= START TKINTER LOOP =========================
root.mainloop()
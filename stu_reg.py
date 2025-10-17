import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

root = tk.Tk()
root.title("Student Registration Form with Email and Phone Number")
root.geometry("800x600")
root.resizable(False, False)

# Variables
name_var = tk.StringVar()
age_var = tk.StringVar()
address_var = tk.StringVar()
gender_var = tk.StringVar()
email_var = tk.StringVar()
phone_var = tk.StringVar()
class_var = tk.StringVar()

# Function to generating student ID
def generate_id():
    try:
        with open("unique.csv", "r") as file:
            return f"S{len(list(csv.reader(file))) + 1:03d}"
    except FileNotFoundError:
        return "S001"

# Saveing data function
def save_data():
    name = name_var.get().strip()
    address = address_var.get().strip()
    gender = gender_var.get()
    email = email_var.get().strip()
    phone = phone_var.get().strip()

    # Validation for email, age and phone number
    if not name or not address or not gender or not email or not phone:
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        age = int(age_var.get())
        if age <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Age must be a positive number!")
        return

    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Invalid email format!")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Error", "Phone number must be 10 digits!")
        return

    student_id = generate_id()

    # Save to CSV
    with open("unique.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, address, gender, email, phone])

    messagebox.showinfo("Success", "Student registered successfully!")

    # Clear fields
    name_var.set("")
    age_var.set("")
    address_var.set("")
    gender_var.set("")
    email_var.set("")
    phone_var.set("")

# Show students
def show_students():
    try:
        with open("unique.csv", "r") as file:
            reader = csv.reader(file)
            data = list(reader)
    except FileNotFoundError:
        messagebox.showerror("Error", "No student records found!")
        return

    win = tk.Toplevel(root)
    win.title("Registered Students")
    win.geometry("700x400")

    tree = ttk.Treeview(win, columns=("ID", "Name", "Age", "Address", "Gender", "Email", "Phone"), show="headings")
    for col in ("ID", "Name", "Age", "Address", "Gender", "Email", "Phone"):
        tree.heading(col, text=col)
        tree.column(col, width=100)
    tree.pack(fill="both", expand=True)

    for row in data:
        tree.insert("", tk.END, values=row)

# Clear records
def clear_records():
    if messagebox.askyesno("Confirm", "Are you sure you want to clear all records?"):
        if os.path.exists("unique.csv"):
            os.remove("unique.csv")
        messagebox.showinfo("Success", "All records cleared!")



# Layout
tk.Label(root, text="Full Name:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=name_var, font=("Arial", 14)).grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Age:", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=age_var, font=("Arial", 14)).grid(row=1, column=1, padx=10, pady=10)

tk.Label(root, text="Address:", font=("Arial", 14)).grid(row=2, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=address_var, font=("Arial", 14)).grid(row=2, column=1, padx=10, pady=10)

tk.Label(root, text="Gender:", font=("Arial", 14)).grid(row=3, column=0, padx=10, pady=10, sticky="w")
tk.Radiobutton(root, text="Male", value="Male", variable=gender_var, font=("Arial", 12)).grid(row=3, column=1, sticky="w")
tk.Radiobutton(root, text="Female", value="Female", variable=gender_var, font=("Arial", 12)).grid(row=4, column=1, sticky="w")

tk.Label(root, text="Email:", font=("Arial", 14)).grid(row=5, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=email_var, font=("Arial", 14)).grid(row=5, column=1, padx=10, pady=10)

tk.Label(root, text="Phone Number:", font=("Arial", 14)).grid(row=6, column=0, padx=10, pady=10, sticky="w")
tk.Entry(root, textvariable=phone_var, font=("Arial", 14)).grid(row=6, column=1, padx=10, pady=10)

tk.Button(root, text="Register", command=save_data, bg="#4CAF50", fg="white", width=15).grid(row=7, column=1, pady=20)
tk.Button(root, text="Show Students", command=show_students, bg="#2196F3", fg="white", width=15).grid(row=8, column=1, pady=5)
tk.Button(root, text="Clear Records", command=clear_records, bg="#f44336", fg="white", width=15).grid(row=9, column=1, pady=5)

root.mainloop()

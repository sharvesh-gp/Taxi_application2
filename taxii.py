import tkinter as tk
from tkinter import messagebox, simpledialog

# Data
taxis = [
    {"id": 1, "available": True},
    {"id": 2, "available": True},
    {"id": 3, "available": True}
]

bookings = []
users = {}
current_user = None

# Checkboxes variables
confirm_booking_var = tk.BooleanVar()
show_available_only_var = tk.BooleanVar()

def register():
    global current_user
    username = simpledialog.askstring("Register", "Enter username:")
    password = simpledialog.askstring("Register", "Enter password:", show="*")
    if username and password:
        if username not in users:
            users[username] = password
            current_user = username
            messagebox.showinfo("Success", "Registered successfully!")
        else:
            messagebox.showwarning("Error", "Username already exists!")

def login():
    global current_user
    username = simpledialog.askstring("Login", "Enter username:")
    password = simpledialog.askstring("Login", "Enter password:", show="*")
    if username in users and users[username] == password:
        current_user = username
        messagebox.showinfo("Success", "Logged in successfully!")
    else:
        messagebox.showerror("Error", "Invalid credentials!")

def logout():
    global current_user
    if current_user:
        messagebox.showinfo("Logout", f"{current_user} logged out.")
        current_user = None
    else:
        messagebox.showwarning("Error", "No user is currently logged in.")

def display_taxis():
    taxi_status = ""
    for taxi in taxis:
        if show_available_only_var.get() and not taxi["available"]:
            continue
        status = "Available" if taxi["available"] else "Booked"
        taxi_status += f"ID: {taxi['id']} | Status: {status}\n"
    if taxi_status == "":
        taxi_status = "No taxis available."
    messagebox.showinfo("Available Taxis", taxi_status)

def calculate_fare(distance):
    base_fare = 50
    per_km = 10
    if distance <= 5:
        fare = base_fare
    else:
        fare = base_fare + (distance - 5) * per_km
    return fare

def book_taxi():
    global current_user
    if not current_user:
        messagebox.showwarning("Error", "Please login first to book a taxi.")
        return

    if confirm_booking_var.get():
        confirm = messagebox.askyesno("Confirm", "Do you really want to book a taxi?")
        if not confirm:
            return

    display_taxis()
    taxi_id = simpledialog.askinteger("Book Taxi", "Enter Taxi ID to book:")
    distance = simpledialog.askinteger("Book Taxi", "Enter travel distance (km):")

    for taxi in taxis:
        if taxi["id"] == taxi_id and taxi["available"]:
            fare = calculate_fare(distance)
            taxi["available"] = False
            booking = {
                "user": current_user,
                "taxi_id": taxi_id,
                "distance": distance,
                "fare": fare
            }
            bookings.append(booking)
            messagebox.showinfo("Success", f"Taxi {taxi_id} booked! Fare: ₹{fare}")
            return
    messagebox.showerror("Error", "Taxi not available or invalid ID.")

def view_bookings():
    global current_user
    if not current_user:
        messagebox.showwarning("Error", "Please login first to view bookings.")
        return

    user_bookings = [b for b in bookings if b["user"] == current_user]
    if not user_bookings:
        messagebox.showinfo("Bookings", "No bookings found.")
    else:
        booking_info = ""
        for b in user_bookings:
            booking_info += f"Taxi {b['taxi_id']} | Distance: {b['distance']} km | Fare: ₹{b['fare']}\n"
        messagebox.showinfo("My Bookings", booking_info)

# Extra functions for new buttons
def clear_bookings():
    bookings.clear()
    for taxi in taxis:
        taxi["available"] = True
    messagebox.showinfo("Reset", "All bookings cleared and taxis reset.")

# Tkinter GUI
root = tk.Tk()
root.title("Taxi Booking System")

tk.Button(root, text="Register", width=20, command=register).pack(pady=5)
tk.Button(root, text="Login", width=20, command=login).pack(pady=5)
tk.Button(root, text="Display Taxis", width=20, command=display_taxis).pack(pady=5)
tk.Button(root, text="Book Taxi", width=20, command=book_taxi).pack(pady=5)
tk.Button(root, text="View My Bookings", width=20, command=view_bookings).pack(pady=5)
tk.Button(root, text="Logout", width=20, command=logout).pack(pady=5)
tk.Button(root, text="Exit", width=20, command=root.quit).pack(pady=5)

# New Buttons
tk.Button(root, text="Clear All Bookings", width=20, command=clear_bookings).pack(pady=5)

# Checkboxes
tk.Checkbutton(root, text="Confirm before booking", variable=confirm_booking_var).pack(pady=5)
tk.Checkbutton(root, text="Show only available taxis", variable=show_available_only_var).pack(pady=5)

root.mainloop()
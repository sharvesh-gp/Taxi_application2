taxis = [
    {"id": 1, "available": True},
    {"id": 2, "available": True},
    {"id": 3, "available": True}
]

bookings = []
users = {}
current_user = None


def register():
    global current_user
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username not in users:
        users[username] = password
        current_user = username
        print("Registered successfully!")
    else:
        print("Username already exists!")


def login():
    global current_user
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username] == password:
        current_user = username
        print("Logged in successfully!")
    else:
        print("Invalid credentials!")


def logout():
    global current_user
    if current_user:
        print(f"{current_user} logged out.")
        current_user = None
    else:
        print("No user is currently logged in.")


def display_taxis():
    print("Available Taxis:")
    for taxi in taxis:
        status = "Available" if taxi["available"] else "Booked"
        print(f"ID: {taxi['id']} | Status: {status}")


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
        print("Please login first to book a taxi.")
        return

    display_taxis()
    taxi_id = int(input("Enter Taxi ID to book: "))
    distance = int(input("Enter travel distance (km): "))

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
            print(f"{taxi_id} booked successfully! Fare: ₹{fare}")
            return
    print("Taxi not available or invalid ID.")


def view_bookings():
    global current_user
    if not current_user:
        print("Please login first to view bookings.")
        return

    print(f"Bookings for {current_user}:")
    user_bookings = [b for b in bookings if b["user"] == current_user]
    if not user_bookings:
        print("No bookings found.")
    else:
        for b in user_bookings:
            print(f"Taxi {b['taxi_id']} | Distance: {b['distance']} km | Fare: ₹{b['fare']}")

def main():
    while True:
        print("\n--- Taxi Booking System ---")
        print("1. Register")
        print("2. Login")
        print("3. Display Taxis")
        print("4. Book Taxi")
        print("5. View My Bookings")
        print("6. Logout")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            display_taxis()
        elif choice == "4":
            book_taxi()
        elif choice == "5":
            view_bookings()
        elif choice == "6":
            logout()
        elif choice == "7":
            print("You are logged out...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
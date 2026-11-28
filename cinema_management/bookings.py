
bookings = []


def add_booking():
    customer = input("Enter customer name: ")
    movie = input("Enter movie title: ")
    hall = input("Enter hall name: ")
    seats = int(input("Enter number of seats: "))
    price = float(input("Enter ticket price: "))

    booking = {
        "customer": customer,
        "movie": movie,
        "hall": hall,
        "seats": seats,
        "total_price": seats * price
    }

    bookings.append(booking)
    print("Booking added successfully!")
    print(f"Total price: {booking['total_price']}")


def show_bookings():
    if not bookings:
        print("No bookings available.")
        return

    print("\n=== BOOKING LIST ===")

    for index, booking in enumerate(bookings, start=1):
        print(f"{index}. Customer: {booking['customer']}")
        print(f"   Movie: {booking['movie']}")
        print(f"   Hall: {booking['hall']}")
        print(f"   Seats: {booking['seats']}")
        print(f"   Total: {booking['total_price']}")


def search_booking():
    customer = input("Enter customer name: ")

    for booking in bookings:
        if booking["customer"].lower() == customer.lower():
            print("Booking found!")
            print(booking)
            return

    print("Booking not found.")


def delete_booking():
    customer = input("Enter customer name: ")

    for booking in bookings:
        if booking["customer"].lower() == customer.lower():
            bookings.remove(booking)
            print("Booking deleted successfully!")
            return

    print("Booking not found.")

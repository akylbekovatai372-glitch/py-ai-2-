
bookings = []


def add_booking():
    cust = input("Enter customer name: ")
    movie = input("Enter movie title: ")
    hall = input("Enter hall name: ")
    seats = int(input("Enter number of seats: "))
    price = float(input("Enter ticket price: "))

    booking = {
        "cust": cust,
        "movie": movie,
        "hall": hall,
        "seats": seats,
        "t_price": seats * price
    }

    bookings.append(booking)
    print("Booking added successfully!")
    print("Total price:", booking["t_price"])


def show_bookings():
    if len(bookings) == 0:
        print("No bookings available.")
        return

    for i, booking in enumerate(bookings, start=1):
        print(i, booking["cust"])
        print("Movie:", booking["movie"])
        print("Hall:", booking["hall"])
        print("Seats:", booking["seats"])
        print("Total price:", booking["t_price"])


def search_booking():
    cust = input("Enter customer name: ")

    for booking in bookings:
        if booking["cust"].lower() == cust.lower():
            print("Booking found!")
            print(booking)
            return

    print("Booking not found.")


def delete_booking():
    cust = input("Enter customer name: ")

    for booking in bookings:
        if booking["cust"].lower() == cust.lower():
            bookings.remove(booking)
            print("Booking deleted successfully!")
            return

    print("Booking not found.")
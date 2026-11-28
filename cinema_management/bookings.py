
def add_booking(bookings, sessions, halls):
    if not sessions:
        print("No sessions available.")
        return

    print("\n=== AVAILABLE SESSIONS ===")
    for session in sessions:
        print(
            "ID:", session["id"],
            "Movie ID:", session["movie_id"],
            "Hall ID:", session["hall_id"],
            "Date:", session["date"],
            "Time:", session["time"]
        )

    session_id = int(input("Enter session ID: "))

    selected_session = None
    for session in sessions:
        if session["id"] == session_id:
            selected_session = session
            break

    if selected_session is None:
        print("Session not found.")
        return

    customer_name = input("Enter customer name: ").strip()
    if not customer_name:
        print("Customer name cannot be empty.")
        return

    hall = None
    for item in halls:
        if item["id"] == selected_session["hall_id"]:
            hall = item
            break

    if hall is None:
        print("Hall not found.")
        return

    try:
        row = int(input("Enter row: "))
        seat = int(input("Enter seat: "))
    except ValueError:
        print("Please enter numbers.")
        return

    if row < 1 or row > hall["rows"]:
        print("Invalid row.")
        return

    if seat < 1 or seat > hall["seats_per_row"]:
        print("Invalid seat.")
        return

    for booking in bookings:
        if (booking["session_id"] == session_id
                and booking["row"] == row
                and booking["seat"] == seat):
            print("This seat is already booked.")
            return

    booking_id = 1
    if bookings:
        booking_id = max(item["id"] for item in bookings) + 1

    booking = {
        "id": booking_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    }

    bookings.append(booking)
    print("Booking added successfully!")


def show_bookings(bookings, sessions):
    if not bookings:
        print("No bookings available.")
        return

    print("\n=== BOOKING LIST ===")

    for booking in bookings:
        print("Booking ID:", booking["id"])
        print("Session ID:", booking["session_id"])
        print("Customer:", booking["customer_name"])
        print("Row:", booking["row"])
        print("Seat:", booking["seat"])
        print("--------------------")


def cancel_booking(bookings):
    if not bookings:
        print("No bookings available.")
        return

    booking_id = int(input("Enter booking ID: "))

    for booking in bookings:
        if booking["id"] == booking_id:
            bookings.remove(booking)
            print("Booking cancelled successfully!")
            return

    print("Booking not found.")

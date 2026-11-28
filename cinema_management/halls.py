
def add_hall(halls):
    name = input("Enter hall name: ").strip()

    if not name:
        print("Hall name cannot be empty.")
        return

    try:
        rows = int(input("Enter number of rows: "))
        seats_per_row = int(input("Enter seats per row: "))
    except ValueError:
        print("Please enter numbers.")
        return

    if rows <= 0 or seats_per_row <= 0:
        print("Rows and seats must be greater than zero.")
        return

    hall_id = 1
    if halls:
        hall_id = max(hall["id"] for hall in halls) + 1

    hall = {
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }

    halls.append(hall)
    print("Hall added successfully!")


def show_halls(halls):
    if not halls:
        print("No halls available.")
        return

    print("\n=== HALL LIST ===")

    for hall in halls:
        print("ID:", hall["id"])
        print("Name:", hall["name"])
        print("Rows:", hall["rows"])
        print("Seats per row:", hall["seats_per_row"])
        print("Total seats:", hall["rows"] * hall["seats_per_row"])


def delete_hall(halls):
    if not halls:
        print("No halls available.")
        return

    show_halls(halls)

    try:
        hall_id = int(input("Enter hall ID to delete: "))
    except ValueError:
        print("Please enter a number.")
        return

    for hall in halls:
        if hall["id"] == hall_id:
            halls.remove(hall)
            print("Hall deleted successfully!")
            return

    print("Hall not found.")

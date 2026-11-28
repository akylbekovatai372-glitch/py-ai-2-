
halls = []


def add_hall():
    name = input("Enter hall name: ")
    capacity = int(input("Enter hall capacity: "))

    hall = {
        "name": name,
        "capacity": capacity
    }

    halls.append(hall)
    print("Hall added successfully!")


def show_halls():
    if not halls:
        print("No halls available.")
        return

    print("\n=== HALL LIST ===")

    for index, hall in enumerate(halls, start=1):
        print(f"{index}. {hall['name']}")
        print(f"   Capacity: {hall['capacity']} seats")


def search_hall():
    name = input("Enter hall name to search: ")

    for hall in halls:
        if hall["name"].lower() == name.lower():
            print("Hall found!")
            print(hall)
            return

    print("Hall not found.")


def delete_hall():
    name = input("Enter hall name to delete: ")

    for hall in halls:
        if hall["name"].lower() == name.lower():
            halls.remove(hall)
            print("Hall deleted successfully!")
            return

    print("Hall not found.")

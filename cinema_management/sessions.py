
sessions = []


def add_session():
    movie = input("Enter movie title: ")
    hall = input("Enter hall name: ")
    date = input("Enter session date: ")
    time = input("Enter session time: ")
    price = float(input("Enter ticket price: "))

    session = {
        "movie": movie,
        "hall": hall,
        "date": date,
        "time": time,
        "price": price
    }

    sessions.append(session)
    print("Session added successfully!")


def show_sessions():
    if not sessions:
        print("No sessions available.")
        return

    print("\n=== SESSION LIST ===")

    for index, session in enumerate(sessions, start=1):
        print(f"{index}. Movie: {session['movie']}")
        print(f"   Hall: {session['hall']}")
        print(f"   Date: {session['date']}")
        print(f"   Time: {session['time']}")
        print(f"   Price: {session['price']}")


def search_session():
    movie = input("Enter movie title to search: ")

    for session in sessions:
        if session["movie"].lower() == movie.lower():
            print("Session found!")
            print(session)
            return

    print("Session not found.")


def delete_session():
    movie = input("Enter movie title to delete session: ")

    for session in sessions:
        if session["movie"].lower() == movie.lower():
            sessions.remove(session)
            print("Session deleted successfully!")
            return

    print("Session not found.")

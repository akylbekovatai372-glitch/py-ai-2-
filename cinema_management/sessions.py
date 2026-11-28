
def add_session(sessions, movies, halls):
    if not movies:
        print("Add a movie first.")
        return

    if not halls:
        print("Add a hall first.")
        return

    print("\n=== MOVIES ===")
    for movie in movies:
        print(movie["id"], "-", movie["title"])

    try:
        movie_id = int(input("Enter movie ID: "))
    except ValueError:
        print("Please enter a number.")
        return

    movie_exists = False
    for movie in movies:
        if movie["id"] == movie_id:
            movie_exists = True
            break

    if not movie_exists:
        print("Movie not found.")
        return

    print("\n=== HALLS ===")
    for hall in halls:
        print(hall["id"], "-", hall["name"])

    try:
        hall_id = int(input("Enter hall ID: "))
    except ValueError:
        print("Please enter a number.")
        return

    hall_exists = False
    for hall in halls:
        if hall["id"] == hall_id:
            hall_exists = True
            break

    if not hall_exists:
        print("Hall not found.")
        return

    date = input("Enter session date: ").strip()
    time = input("Enter session time: ").strip()

    session_id = 1
    if sessions:
        session_id = max(session["id"] for session in sessions) + 1

    session = {
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }

    sessions.append(session)
    print("Session added successfully!")


def show_sessions(sessions, movies, halls):
    if not sessions:
        print("No sessions available.")
        return

    print("\n=== SESSION LIST ===")

    for session in sessions:
        movie_name = "Unknown"
        hall_name = "Unknown"

        for movie in movies:
            if movie["id"] == session["movie_id"]:
                movie_name = movie["title"]

        for hall in halls:
            if hall["id"] == session["hall_id"]:
                hall_name = hall["name"]

        print("ID:", session["id"])
        print("Movie:", movie_name)
        print("Hall:", hall_name)
        print("Date:", session["date"])
        print("Time:", session["time"])
        print("--------------------")


def delete_session(sessions):
    if not sessions:
        print("No sessions available.")
        return

    try:
        session_id = int(input("Enter session ID to delete: "))
    except ValueError:
        print("Please enter a number.")
        return

    for session in sessions:
        if session["id"] == session_id:
            sessions.remove(session)
            print("Session deleted successfully!")
            return

    print("Session not found.")


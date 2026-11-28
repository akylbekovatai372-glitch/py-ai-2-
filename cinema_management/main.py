
from movies import add_movie, show_movies, delete_movie
from halls import add_hall, show_halls, delete_hall
from sessions import add_session, show_sessions, delete_session
from bookings import add_booking, show_bookings, cancel_booking


def main():
    movies = []
    halls = []
    sessions = []
    bookings = []

    while True:
        print("\n===== CINEMA MANAGEMENT =====")
        print("1. Movies")
        print("2. Halls")
        print("3. Sessions")
        print("4. Bookings")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("\n--- MOVIES ---")
            print("1. Add movie")
            print("2. Show movies")
            print("3. Delete movie")

            option = input("Choose: ")

            if option == "1":
                add_movie(movies)
            elif option == "2":
                show_movies(movies)
            elif option == "3":
                delete_movie(movies)
            else:
                print("Invalid choice")

        elif choice == "2":
            print("\n--- HALLS ---")
            print("1. Add hall")
            print("2. Show halls")
            print("3. Delete hall")

            option = input("Choose: ")

            if option == "1":
                add_hall(halls)
            elif option == "2":
                show_halls(halls)
            elif option == "3":
                delete_hall(halls)
            else:
                print("Invalid choice")

        elif choice == "3":
            print("\n--- SESSIONS ---")
            print("1. Add session")
            print("2. Show sessions")
            print("3. Delete session")

            option = input("Choose: ")

            if option == "1":
                add_session(sessions, movies, halls)
            elif option == "2":
                show_sessions(sessions, movies, halls)
            elif option == "3":
                delete_session(sessions)
            else:
                print("Invalid choice")

        elif choice == "4":
            print("\n--- BOOKINGS ---")
            print("1. Add booking")
            print("2. Show bookings")
            print("3. Cancel booking")

            option = input("Choose: ")

            if option == "1":
                add_booking(bookings, sessions, halls)
            elif option == "2":
                show_bookings(bookings, sessions)
            elif option == "3":
                cancel_booking(bookings)
            else:
                print("Invalid choice")

        elif choice == "0":
            print("Thank you for using Cinema Management!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()


from movies import add_movie, show_movies, search_movie, delete_movie
from halls import add_hall, show_halls, search_hall, delete_hall
from sessions import add_session, show_sessions, search_session, delete_session
from bookings import add_booking, show_bookings, search_booking, delete_booking


def main():

    while True:
        print("===== CINEMA MANAGEMENT =====")
        print("1. Movies")
        print("2. Halls")
        print("3. Sessions")
        print("4. Bookings")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("--- MOVIES ---")
            print("1. Add movie")
            print("2. Show movies")
            print("3. Search movie")
            print("4. Delete movie")

            option = input("Choose: ")

            if option == "1":
                add_movie()
            elif option == "2":
                show_movies()
            elif option == "3":
                search_movie()
            elif option == "4":
                delete_movie()
            else:
                print("Invalid choice")

        elif choice == "2":
            print("\n--- HALLS ---")
            print("1. Add hall")
            print("2. Show halls")
            print("3. Search hall")
            print("4. Delete hall")

            option = input("Choose: ")

            if option == "1":
                add_hall()
            elif option == "2":
                show_halls()
            elif option == "3":
                search_hall()
            elif option == "4":
                delete_hall()
            else:
                print("Invalid choice")

        elif choice == "3":
            print("\n--- SESSIONS ---")
            print("1. Add session")
            print("2. Show sessions")
            print("3. Search session")
            print("4. Delete session")

            option = input("Choose: ")

            if option == "1":
                add_session()
            elif option == "2":
                show_sessions()
            elif option == "3":
                search_session()
            elif option == "4":
                delete_session()
            else:
                print("Invalid choice")

        elif choice == "4":
            print("\n--- BOOKINGS ---")
            print("1. Add booking")
            print("2. Show bookings")
            print("3. Search booking")
            print("4. Delete booking")

            option = input("Choose: ")

            if option == "1":
                add_booking()
            elif option == "2":
                show_bookings()
            elif option == "3":
                search_booking()
            elif option == "4":
                delete_booking()
            else:
                print("Invalid choice")

        elif choice == "0":
            print("Thank you for using Cinema Management!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

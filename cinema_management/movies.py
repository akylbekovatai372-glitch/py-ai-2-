
movies = []


def add_movie():
    title = input("Enter movie title: ")
    genre = input("Enter movie genre: ")
    duration = int(input("Enter duration (minutes): "))

    movie = {
        "title": title,
        "genre": genre,
        "duration": duration
    }

    movies.append(movie)
    print("Movie added successfully!")


def show_movies():
    if not movies:
        print("No movies available.")
        return

    print("\n=== MOVIE LIST ===")

    for index, movie in enumerate(movies, start=1):
        print(f"{index}. {movie['title']}")
        print(f"   Genre: {movie['genre']}")
        print(f"   Duration: {movie['duration']} minutes")


def search_movie():
    title = input("Enter movie title to search: ")

    for movie in movies:
        if movie["title"].lower() == title.lower():
            print("Movie found!")
            print(movie)
            return

    print("Movie not found.")


def delete_movie():
    title = input("Enter movie title to delete: ")

    for movie in movies:
        if movie["title"].lower() == title.lower():
            movies.remove(movie)
            print("Movie deleted successfully!")
            return

    print("Movie not found.")

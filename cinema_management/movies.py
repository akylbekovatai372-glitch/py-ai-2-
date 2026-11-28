
def add_movie(movies):
    title = input("Enter movie title: ").strip()
    if not title:
        print("Movie title cannot be empty.")
        return

    genre = input("Enter movie genre: ").strip()
    duration = int(input("Enter duration (minutes): "))

    movie_id = 1
    if movies:
        movie_id = max(movie["id"] for movie in movies) + 1

    movie = {
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": duration
    }

    movies.append(movie)
    print("Movie added successfully!")


def show_movies(movies):
    if not movies:
        print("No movies available.")
        return

    print("\n=== MOVIE LIST ===")
    for movie in movies:
        print("ID:", movie["id"])
        print("Title:", movie["title"])
        print("Genre:", movie["genre"])
        print("Duration:", movie["duration"], "minutes")


def delete_movie(movies):
    if not movies:
        print("No movies available.")
        return

    show_movies(movies)
    try:
        movie_id = int(input("Enter movie ID to delete: "))
    except ValueError:
        print("Please enter a number.")
        return

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Movie deleted successfully!")
            return

    print("Movie not found.")

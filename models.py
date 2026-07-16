class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone


class Movie:
    def __init__(self, movie_id, name, show_time, price):
        self.movie_id = movie_id
        self.name = name
        self.show_time = show_time
        self.price = price


movies = [
    Movie(1, "Lenin", "10:00 AM", 180),
    Movie(2, "Evil Dead", "1:30 PM", 200),
    Movie(3, "The Oadessy", "5:00 PM", 220),
    Movie(4, "Spider Man ", "9:00 PM", 250)
]


def display_movies():
    print("\nAvailable Movies")

    print("ID\tMovie\t\tShow Time\tPrice")

    for movie in movies:
        print(f"{movie.movie_id}\t{movie.name}\t\t{movie.show_time}\t₹{movie.price}")


def get_movie(movie_id):
    for movie in movies:
        if movie.movie_id == movie_id:
            return movie
    return None
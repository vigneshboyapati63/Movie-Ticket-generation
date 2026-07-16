from models import Customer, display_movies, get_movie
from booking import calculate_bill, generate_ticket


def main():


    print(" BOX OFFICE TICKET BOOKING ")

    name = input("Enter Customer Name : ")
    phone = input("Enter Phone Number  : ")

    customer = Customer(name, phone)

    display_movies()

    movie_id = int(input("\nEnter Movie ID : "))

    movie = get_movie(movie_id)

    if movie is None:
        print("Invalid Movie ID")
        return

    seats = int(input("Enter Number of Seats : "))

    subtotal, gst, total = calculate_bill(movie.price, seats)

    ticket = generate_ticket(
        customer,
        movie,
        seats,
        subtotal,
        gst,
        total
    )

    print(ticket)



if __name__ == "__main__":
    main()
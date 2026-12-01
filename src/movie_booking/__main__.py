from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    system = BookingSystem()
    movie = Movie("The Batman", 20)
    customer = Customer("John", 25)

    print("Movie Ticket Booking System")
    print("---------------------------")
    print(f"Movie: {movie.title}")
    print(f"Customer: {customer.name}")
    print(f"Customer age: {customer.age}")
    print(f"Available seats before booking: {movie.available_seats}")
    print("Requested tickets: 2")

    result = system.book_ticket(customer, movie, 2)

    print(f"Result: {result['message']}")
    print(f"Available seats after booking: {movie.available_seats}")


if __name__ == "__main__":
    main()
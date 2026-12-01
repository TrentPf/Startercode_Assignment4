from drivers.booking_driver import BookingDriver


def test_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_succeeded()
    assert driver.booking_message() == "Booking successful"
    assert driver.remaining_seats() == 18


def test_minimum_age_and_exact_capacity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 13)

    # When
    driver.book_tickets(5)

    # Then
    assert driver.booking_succeeded()
    assert driver.booking_message() == "Booking successful"
    assert driver.remaining_seats() == 0


def test_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 12)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.booking_succeeded()
    assert driver.booking_message() == (
        "Customer does not meet age requirement"
    )
    assert driver.remaining_seats() == 20


def test_zero_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_negative_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(-1)

    # Then
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_insufficient_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 3)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(4)

    # Then
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Not enough seats available"
    assert driver.remaining_seats() == 3


def test_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 0)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.booking_succeeded()
    assert driver.booking_message() == "Movie sold out"
    assert driver.remaining_seats() == 0
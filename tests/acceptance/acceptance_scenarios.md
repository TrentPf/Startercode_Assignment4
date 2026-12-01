Feature: Movie Ticket Booking

Scenario 1: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds
And 18 seats remain available

Scenario 2: Minimum-age customer and exact capacity
Given a movie has 5 seats
And a customer is 13 years old
When 5 tickets are booked
Then booking succeeds
And 0 seats remain available

Scenario 3: Underage customer
Given a movie has 20 seats
And a customer is 12 years old
When 1 tickets are booked
Then booking fails
And age requirement message is displayed
And 20 seats remain available

Scenario 4: Zero ticket quantity
Given a movie has 20 seats
And a customer is 25 years old
When 0 tickets are booked
Then booking fails
And invalid ticket quantity message is displayed
And 20 seats remain available

Scenario 5: Negative ticket quantity
Given a movie has 20 seats
And a customer is 25 years old
When -1 tickets are booked
Then booking fails
And invalid ticket quantity message is displayed
And 20 seats remain available

Scenario 6: Insufficient seats
Given a movie has 3 seats
And a customer is 25 years old
When 4 tickets are booked
Then booking fails
And insufficient seats message is displayed
And 3 seats remain available

Scenario 7: Sold out movie
Given a movie has 0 seats
And a customer is 25 years old
When 1 tickets are booked
Then booking fails
And sold-out message is displayed
And 0 seats remain available
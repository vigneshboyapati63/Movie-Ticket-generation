from datetime import datetime
import random

GST = 0.18


def calculate_bill(price, seats):
    subtotal = price * seats
    gst = subtotal * GST
    total = subtotal + gst

    return subtotal, gst, total


def generate_ticket(customer, movie, seats, subtotal, gst, total):

    ticket_no = random.randint(1000, 9999)

    ticket = f"""
          MOVIE TICKET

Ticket No : {ticket_no}

Customer  : {customer.name}
Phone     : {customer.phone}

Movie     : {movie.name}
Show Time : {movie.show_time}

Seats     : {seats}

Subtotal  : ₹{subtotal:.2f}
GST (18%) : ₹{gst:.2f}
Total     : ₹{total:.2f}

Booking Time :
{datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")}

Enjoy Your Movie!
"""

    return ticket
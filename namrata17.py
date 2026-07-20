#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Train Ticket Booking System

bookings = []

def book_ticket():
    name = input("Enter Passenger Name: ")
    age = int(input("Enter Age: "))
    train = input("Enter Train Name: ")
    source = input("Enter Source Station: ")
    destination = input("Enter Destination Station: ")

    booking = {
        "Name": name,
        "Age": age,
        "Train": train,
        "Source": source,
        "Destination": destination
    }

    bookings.append(booking)
    print("\nTicket Booked Successfully!\n")


def view_tickets():
    if len(bookings) == 0:
        print("\nNo Bookings Found!\n")
    else:
        print("\n----- Booked Tickets -----")
        for i, b in enumerate(bookings, start=1):
            print(f"\nTicket {i}")
            print("Passenger Name :", b["Name"])
            print("Age            :", b["Age"])
            print("Train          :", b["Train"])
            print("Source         :", b["Source"])
            print("Destination    :", b["Destination"])


def cancel_ticket():
    if len(bookings) == 0:
        print("\nNo Tickets to Cancel!\n")
        return

    view_tickets()
    n = int(input("\nEnter Ticket Number to Cancel: "))

    if 1 <= n <= len(bookings):
        bookings.pop(n - 1)
        print("Ticket Cancelled Successfully!")
    else:
        print("Invalid Ticket Number!")


while True:
    print("\n===== TRAIN TICKET BOOKING SYSTEM =====")
    print("1. Book Ticket")
    print("2. View Tickets")
    print("3. Cancel Ticket")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_ticket()
    elif choice == "2":
        view_tickets()
    elif choice == "3":
        cancel_ticket()
    elif choice == "4":
        print("Thank You for Using Train Ticket Booking System!")
        break
    else:
        print("Invalid Choice! Please Try Again.")


# In[ ]:






# perfect number


# n=int(input("enter a number:"))
# total=0
# for i in range(1,n):
#     if n%i==0:
#         total+=1
#         if total==n:
#             print("perfect number")
#         else:
#             print("not perfect")


# billsystem

# n=int(input("enter a product name"))
# total=0
# for i in range(n):
#     name=input("enter product name:")
#     quantity=float(input("enter quantity:"))
#     price=float(input("enter the price"))

#     amount=quantity*price
#     total=+amount
#     print(total)

#     if total>5000:
#         discount=total*10
#         total=total-discount
#         print("discount;",discount)
#         print("final bill amount;",total)


# pattern

# size=6
# for i in range():
#     for j in range():
#         n="*"


# machinetest

def book_room(Bookings):

    room_number=int(input("enter room number"))
    guestname=input("enter guestname:")
    room_type=input("enter room type:")
    number_days=int(input("enter number of days:"))
    price=float(input("enter the price:"))

    if room_number in Bookings:
        print("Room Number Already exist.")
    else:
        room_number>0 and price>0
        print
        Bookings[book_room]
        {   
            "room:",room_number,
            "guestname:",guestname,
            "room_type:",room_type,
            "days:",number_days,
            "price:",price
        }
        print("Room Booked Successfully")
    else:
    print("invalid days or invalid price")


def view_booking(Bookings):
    if not Bookings:
        print("No Booking Records Found")
    else:
        for room,details in Bookings.items():

           print("guestname:",details[guestname])
           print("room_number:",details[room_number])
           print("room_type:",details[room_type])
           print("days:",details[number_days])
           print("price:",details[price])


def search_bookings(Bookings):
            room_number=int(input("Enter The Room Number:"))
            if room_number in book_room:
                 print(Bookings[book_room])
            else:
                 print("Booking not found")

def update_days(Bookings):
     room_number=int(input("enter the room number:" ))
     if room_number in Bookings:
          days=int(input("Enter The Room Number:"))

          if days>0:
               Bookings[room_number][days]=days
               print("booking days updated successfully.")
          else:
               print("invalid days")
     else:
          print("booking not found")

def cancel_booking(Bookings):
    room_number=int(input("enter the room number:" ))
    
    if room_number in Bookings:
        del bookings[room_number]
        print("Booking cancelled successfully")

    else:
        print("Booking not found")

        Bookings= {}
  

 while True:

    print("\nHOTEL ROOM BOOKING SYSTEM")
    print("1. Book Room")
    print("2. View Booking")
    print("3. Search Booking")
    print("4. Update Booking")
    print("5. Cancel Booking")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        book_room(bookings)

    elif choice == 2:
        view_booking(bookings)

    elif choice == 3:
        search_bookings(bookings)

    elif choice == 4:
        update_days(bookings)

    elif choice == 5:
        cancel_booking(bookings)

    elif choice == 6:
        print("Thank you. Program terminated.")
        break

    else:
        print("Invalid choice")



     
        
     

                 
                 



import streamlit as st
import json
import os
# ---------------- OOP Classes ----------------

class Room:

    def __init__(self, room_no, category, price):
        self.room_no = room_no
        self.category = category
        self.price = price
        self.available = True

class Reservation:

    def __init__(self, customer, room, days):
        self.customer = customer
        self.room = room
        self.days = days
        self.amount = room.price * days

# ---------------- File Handling ----------------

FILE = "hotel_data.json"

def load_data():

    if os.path.exists(FILE):

        with open(FILE,"r") as f:
            return json.load(f)

    else:

        rooms = [

            {
            "room_no":101,
            "category":"Standard",
            "price":2000,
            "available":True
            },

            {
            "room_no":201,
            "category":"Deluxe",
            "price":4000,
            "available":True
            },

            {
            "room_no":301,
            "category":"Suite",
            "price":7000,
            "available":True
            }

        ]

        save_data(rooms)

        return rooms

def save_data(data):

    with open(FILE,"w") as f:

        json.dump(data,f,indent=4)

# ---------------- Streamlit UI ----------------

st.title("🏨 Hotel Reservation System")

rooms = load_data()

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Search Rooms",
        "Book Room",
        "Cancel Reservation",
        "View Bookings"
    ]
)

# Search Rooms

if menu=="Search Rooms":

    st.header("Available Rooms")

    for r in rooms:

        if r["available"]:

            st.write(
            f"""
            Room No: {r['room_no']}
            
            Category: {r['category']}
            
            Price: ₹{r['price']} / day
            """
            )


# Booking

elif menu=="Book Room":

    st.header("Book Hotel Room")

    name = st.text_input("Customer Name")

    category = st.selectbox(
        "Room Category",
        [
            "Standard",
            "Deluxe",
            "Suite"
        ]
    )

    days = st.number_input(
        "Number of Days",
        min_value=1
    )

    if st.button("Confirm Booking"):


        for r in rooms:


            if r["category"]==category and r["available"]:


                reservation = {

                    "customer":name,
                    "room_no":r["room_no"],
                    "category":r["category"],
                    "days":days,
                    "amount":r["price"]*days

                }


                r["available"]=False

                save_data(rooms)

                st.success("Booking Successful")

                st.write(
                    "Payment Amount: ₹",
                    reservation["amount"]
                )

                break

        else:

            st.error("Room not available")

# Cancel Booking

elif menu=="Cancel Reservation":

    st.header("Cancel Booking")

    room_no = st.number_input(
        "Enter Room Number"
    )

    if st.button("Cancel"):

        for r in rooms:

            if r["room_no"]==room_no:

                r["available"]=True

                save_data(rooms)

                st.success(
                    "Reservation Cancelled"
                )

                break

# View Booking

elif menu=="View Bookings":

    st.header("Booking Details")

    found=False

    for r in rooms:

        if not r["available"]:

            st.write(
            f"""
            Room Number: {r['room_no']}
            
            Category: {r['category']}
            
            Status: Booked
            """
            )

            found=True
            
    if not found:

        st.info(
        "No bookings available"
        )
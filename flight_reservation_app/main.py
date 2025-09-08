# /flight_reservation_app/main.py

import tkinter as tk
from tkinter import ttk

# Import page classes
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditPage

class FlightApp(tk.Tk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # App window configuration
        self.title("Flight Reservation System")
        self.geometry("800x600")

        # Container frame for all pages
        container = ttk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        # Create and store each page
        for F in (HomePage, BookingPage, ReservationsPage, EditPage):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Start with the HomePage
        self.show_frame("HomePage")

    def show_frame(self, page_name, reservation_id=None):
        """
        Show a frame for the given page name.
        If reservation_id is provided, pass it to the EditPage.
        """
        frame = self.frames[page_name]
        
        # Special handling for EditPage to pass the reservation ID
        if page_name == "EditPage" and reservation_id is not None:
            frame.set_reservation_id(reservation_id)
        
        # Special handling for ReservationsPage to refresh its content
        if page_name == "ReservationsPage":
            frame.populate_reservations()
            
        frame.tkraise()

if __name__ == "__main__":
    app = FlightApp()
    app.mainloop()
# /flight_reservation_app/home.py

import tkinter as tk
from tkinter import ttk

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Title Label
        label = ttk.Label(self, text="Flight Reservation System", font=("Helvetica", 24, "bold"))
        label.pack(pady=40, padx=10)
        
        # Frame for buttons
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)

        # Style for buttons
        style = ttk.Style()
        style.configure("TButton", font=("Helvetica", 12), padding=10)

        # Navigation Buttons
        book_button = ttk.Button(button_frame, text="Book a Flight",
                                 command=lambda: controller.show_frame("BookingPage"))
        book_button.grid(row=0, column=0, padx=20, pady=10)

        view_button = ttk.Button(button_frame, text="View Reservations",
                                 command=lambda: controller.show_frame("ReservationsPage"))
        view_button.grid(row=0, column=1, padx=20, pady=10)
# /flight_reservation_app/booking.py

import tkinter as tk
from tkinter import ttk, messagebox
import database

class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        # Title
        label = ttk.Label(self, text="Book a New Flight", font=("Helvetica", 18, "bold"))
        label.pack(pady=20, padx=10)

        # Form Frame
        form_frame = ttk.Frame(self, padding="20 20 20 20")
        form_frame.pack(fill="both", expand=True)

        # Field Labels and Entries
        fields = ["Passenger Name:", "Flight Number:", "Departure:", "Destination:", "Date (YYYY-MM-DD):", "Seat Number:"]
        self.entries = {}

        for i, field in enumerate(fields):
            lbl = ttk.Label(form_frame, text=field)
            lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = ttk.Entry(form_frame, width=40)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")
            self.entries[field] = entry

        # Submit Button
        submit_button = ttk.Button(self, text="Submit Reservation", command=self.submit_reservation)
        submit_button.pack(pady=20)

        # Back Button
        back_button = ttk.Button(self, text="Back to Home", command=lambda: controller.show_frame("HomePage"))
        back_button.pack(pady=10)
    
    def submit_reservation(self):
        """Gathers data from entry fields and saves it to the database."""
        values = [self.entries[f].get() for f in self.entries]
        
        # Basic validation to check if any field is empty
        if not all(values):
            messagebox.showerror("Error", "All fields are required.")
            return

        database.add_reservation(*values)
        messagebox.showinfo("Success", "Reservation has been booked successfully!")
        
        # Clear fields after submission
        for entry in self.entries.values():
            entry.delete(0, tk.END)
            
        self.controller.show_frame("ReservationsPage")
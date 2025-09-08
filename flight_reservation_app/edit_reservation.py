# /flight_reservation_app/edit_reservation.py

import tkinter as tk
from tkinter import ttk, messagebox
import database

class EditPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.reservation_id = None

        label = ttk.Label(self, text="Edit Reservation", font=("Helvetica", 18, "bold"))
        label.pack(pady=20, padx=10)

        form_frame = ttk.Frame(self, padding="20 20 20 20")
        form_frame.pack(fill="both", expand=True)

        fields = ["Passenger Name:", "Flight Number:", "Departure:", "Destination:", "Date (YYYY-MM-DD):", "Seat Number:"]
        self.entries = {}

        for i, field in enumerate(fields):
            lbl = ttk.Label(form_frame, text=field)
            lbl.grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = ttk.Entry(form_frame, width=40)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")
            self.entries[field.split(":")[0].replace(" (YYYY-MM-DD)", "")] = entry # Use clean key

        update_button = ttk.Button(self, text="Update Reservation", command=self.update_reservation)
        update_button.pack(pady=20)

        back_button = ttk.Button(self, text="Back to Reservations", command=lambda: controller.show_frame("ReservationsPage"))
        back_button.pack(pady=10)
    
    def set_reservation_id(self, reservation_id):
        """Receive the reservation ID and populate the form."""
        self.reservation_id = reservation_id
        reservation = database.get_reservation_by_id(self.reservation_id)
        
        # Unpack reservation data into entry fields
        if reservation:
            # Map database columns to entry keys
            mapping = {
                'Passenger Name': reservation[1],
                'Flight Number': reservation[2],
                'Departure': reservation[3],
                'Destination': reservation[4],
                'Date': reservation[5],
                'Seat Number': reservation[6]
            }
            for key, entry in self.entries.items():
                entry.delete(0, tk.END)
                entry.insert(0, mapping.get(key, ""))

    def update_reservation(self):
        """Collects updated data and saves it to the database."""
        values = [entry.get() for entry in self.entries.values()]
        
        if not all(values):
            messagebox.showerror("Error", "All fields are required.")
            return

        database.update_reservation(self.reservation_id, *values)
        messagebox.showinfo("Success", "Reservation updated successfully!")
        self.controller.show_frame("ReservationsPage")
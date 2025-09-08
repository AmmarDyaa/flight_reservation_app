# /flight_reservation_app/reservations.py

import tkinter as tk
from tkinter import ttk, messagebox
import database

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        label = ttk.Label(self, text="All Reservations", font=("Helvetica", 18, "bold"))
        label.pack(pady=20, padx=10)

        # Frame for Treeview and scrollbar
        tree_frame = ttk.Frame(self)
        tree_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Scrollbar
        tree_scroll = ttk.Scrollbar(tree_frame)
        tree_scroll.pack(side="right", fill="y")

        # Treeview widget to display reservations
        self.tree = ttk.Treeview(tree_frame, columns=("ID", "Name", "Flight #", "Departure", "Destination", "Date", "Seat #"), 
                                 show="headings", yscrollcommand=tree_scroll.set)
        
        tree_scroll.config(command=self.tree.yview)

        # Define column headings
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Passenger Name")
        self.tree.heading("Flight #", text="Flight Number")
        self.tree.heading("Departure", text="Departure")
        self.tree.heading("Destination", text="Destination")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Seat #", text="Seat Number")

        # Configure column widths
        self.tree.column("ID", width=40, anchor="center")
        self.tree.column("Name", width=150)
        self.tree.column("Flight #", width=100, anchor="center")
        self.tree.column("Departure", width=120)
        self.tree.column("Destination", width=120)
        self.tree.column("Date", width=100, anchor="center")
        self.tree.column("Seat #", width=80, anchor="center")
        
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Visibility>", self.populate_reservations) # Refresh when page is shown

        # Buttons Frame
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)
        
        edit_button = ttk.Button(button_frame, text="Edit Selected", command=self.edit_selected)
        edit_button.grid(row=0, column=0, padx=10)
        
        delete_button = ttk.Button(button_frame, text="Delete Selected", command=self.delete_selected)
        delete_button.grid(row=0, column=1, padx=10)
        
        back_button = ttk.Button(button_frame, text="Back to Home", command=lambda: controller.show_frame("HomePage"))
        back_button.grid(row=0, column=2, padx=10)

    def populate_reservations(self, event=None):
        """Clears the tree and populates it with fresh data from the database."""
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        reservations = database.get_all_reservations()
        for res in reservations:
            self.tree.insert("", "end", values=res)
            
    def edit_selected(self):
        """Get selected reservation ID and switch to the edit page."""
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showerror("Error", "Please select a reservation to edit.")
            return
            
        reservation_id = self.tree.item(selected_item)['values'][0]
        self.controller.show_frame("EditPage", reservation_id)

    def delete_selected(self):
        """Delete the selected reservation from the database."""
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showerror("Error", "Please select a reservation to delete.")
            return
            
        reservation_data = self.tree.item(selected_item)['values']
        reservation_id = reservation_data[0]
        passenger_name = reservation_data[1]
        
        # Confirmation dialog
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete the reservation for {passenger_name}?"):
            database.delete_reservation(reservation_id)
            messagebox.showinfo("Success", "Reservation deleted successfully.")
            self.populate_reservations()
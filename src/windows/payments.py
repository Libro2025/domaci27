import tkinter as tk

def show_payment_window(root):
    payments = ['Matija, 500, 23.11.2026', 'Lara, 600, 30.12.2026']

    listbox = tk.Listbox(root)
    listbox.pack(side='left')

    for payment in payments:
        listbox.insert(tk.END, payment)
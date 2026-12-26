import tkinter as tk
from src.windows.users import show_users_window
from src.windows.payments import show_payment_window

def switch_navigation_window(event, content):
    listbox = event.widget
    selection = listbox.curselection()
    name = listbox.get(selection)

    for child in content.winfo_children():
        child.destroy()

    if name.lower() == 'uplate':
        show_payment_window(content)
    else:
        show_users_window(content)

def show_navigation(root):
    nav_items = ['Uplate', 'Korisnici', 'Dodavanje uplata']

    navigation = tk.Listbox(root)
    navigation.pack(side='left', fill='y', padx='10')

    for item in nav_items:
        navigation.insert(tk.END, item)

    return navigation

import tkinter as tk
from src.windows.users import show_users_window
from src.windows.payments import show_payment_window
from src.windows.add_user import add_new_user
from src.windows.add_payments import add_new_payment

def switch_navigation_window(event, content):
    listbox = event.widget
    selection = listbox.curselection()

    if not selection:
        return

    name = listbox.get(selection)

    for child in content.winfo_children():
        child.destroy()

    if name.lower() == 'uplate':
        show_payment_window(content)
    elif name.lower() == 'korisnici':
        show_users_window(content)
    elif name.lower() == 'dodavanje uplata':
        add_new_payment(content)
    else:
        add_new_user(content)


def show_navigation(root):
    nav_items = ['Uplate', 'Korisnici', 'Dodavanje uplata', 'Dodavanje korisnika']

    navigation = tk.Listbox(root)
    navigation.pack(side='left', fill='y', padx='10')

    for item in nav_items:
        navigation.insert(tk.END, item)

    return navigation

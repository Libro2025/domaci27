import tkinter as tk

def show_users_window(root):
    users_list = ['Matija', 'Lara', 'Marko']

    users = tk.Listbox(root)
    users.pack(side='left', fill='y')

    for user in users_list:
        users.insert(tk.END, user)
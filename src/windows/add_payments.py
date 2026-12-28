import tkinter as tk
from datetime import datetime
from tkinter import ttk
from src.core.database import connect_to_db

def save_payment(user_combo, amount_entry, user_map):
    username = user_combo.get()
    if username not in user_map:
        print("Odaberi korisnika!")
        return

    try:
        amount = int(amount_entry.get())
    except ValueError:
        print("Iznos mora biti cijeli broj, npr. 50")
        return

    connection = connect_to_db()
    cursor = connection.cursor()
    query = "INSERT INTO payments (user_id, amount) VALUES (%s, %s)"
    cursor.execute(query, (user_map[username], amount))
    connection.commit()
    connection.close()

def add_new_payment(root):
    connection = connect_to_db()
    cursor = connection.cursor()
    cursor.execute("SELECT id, username FROM users")
    users = cursor.fetchall()
    connection.close()

    user_map = {user['username']: user['id'] for user in users}

    # name
    tk.Label(root, text="Ime korisnika:").pack(pady=(30, 5))
    user_combo = ttk.Combobox(root, values=list(user_map.keys()), state="readonly", width=30)
    user_combo.set("Odaberi korisnika...")
    user_combo.pack(pady=(0, 10))

    # amount
    tk.Label(root, text="Iznos uplate:").pack(pady=(30, 5))
    amount_entry = tk.Entry(root, width=30)
    amount_entry.pack(pady=(0, 10))

    # current date
    tk.Label(root, text="Uplata kreirana:", font=("Arial", 14)).pack(pady=(30, 5))
    date = tk.StringVar(value=datetime.now().strftime("%d.%m.%Y"))
    dob_entry = tk.Entry(root, textvariable=date, state="readonly", width=30)
    dob_entry.pack(pady=(0, 10))

    tk.Button(root,
              text="Dodaj uplatu",
              font=("Arial", 16),
              command=lambda: save_payment(user_combo, amount_entry, user_map)
    ).pack()
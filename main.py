import tkinter as tk
from src.components.navigation import show_navigation, switch_navigation_window
from src.components.body_frame import show_body_frame
from src.core.database import connect_to_db

def init():
    root = tk.Tk()
    root.geometry("1080x720")
    root.title('Korisnici i uplate')

    navigation = show_navigation(root)
    content = show_body_frame(root)

    navigation.bind("<<ListboxSelect>>", lambda event: switch_navigation_window(event, content))

    root.mainloop()

init()
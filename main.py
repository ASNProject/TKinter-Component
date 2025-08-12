import tkinter as tk
from tkinter import ttk
from widgets.labeled_entry import LabeledEntry  # Import komponen custom

root = tk.Tk()
root.geometry("400x200")
root.title("Contoh Widget Reusable")

# Gunakan komponen custom
username_input = LabeledEntry(root, "Username:")
username_input.pack(fill="x", pady=5, padx=10)

email_input = LabeledEntry(root, "Email:")
email_input.pack(fill="x", pady=5, padx=10)


# Tombol untuk menampilkan data
def show_data():
    print("Username:", username_input.get_value())
    print("Email:", email_input.get_value())


ttk.Button(root, text="Print Data", command=show_data).pack(pady=10)

root.mainloop()

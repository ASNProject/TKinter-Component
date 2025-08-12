import tkinter as tk
from tkinter import ttk


class LabeledEntry(tk.Frame):
    def __init__(self, parent, label_text, **kwargs):
        super().__init__(parent, **kwargs)

        self.label = ttk.Label(self, text=label_text)
        self.label.pack(side="left", padx=5)

        self.entry_var = tk.StringVar()
        self.entry = ttk.Entry(self, textvariable=self.entry_var)
        self.entry.pack(side="left", fill="x", expand=True, padx=5)

    def get_value(self):
        return self.entry_var.get()

    def set_value(self, value):
        self.entry_var.set(value)

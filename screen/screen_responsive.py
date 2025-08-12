import tkinter as tk

root = tk.Tk()
root.title("Responsive Tkinter")
root.geometry("600x400")

# Atur semua baris dan kolom agar fleksibel
for row in range(2):
    root.rowconfigure(row, weight=1)  # tinggi proporsional
for col in range(2):
    root.columnconfigure(col, weight=1)  # lebar proporsional

# Frame 1
frame1 = tk.Frame(root, bg="lightblue")
frame1.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
tk.Label(frame1, text="Label 1", font=("Arial", 14)).pack(expand=True, fill="both")

# Frame 2
frame2 = tk.Frame(root, bg="lightgreen")
frame2.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
tk.Button(frame2, text="Button 1", font=("Arial", 14)).pack(expand=True, fill="both")

# Frame 3
frame3 = tk.Frame(root, bg="lightyellow")
frame3.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
tk.Entry(frame3, font=("Arial", 14)).pack(expand=True, fill="both", padx=10, pady=10)

# Frame 4
frame4 = tk.Frame(root, bg="lightpink")
frame4.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
tk.Text(frame4, font=("Arial", 14)).pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()

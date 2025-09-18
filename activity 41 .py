import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principle = float(principle_entry.get())
        time = float(time_entry.get())
        rate = float(rate_entry.get()) / 100

        # Simple Interest
        si = principle * rate * time

        # Compound Interest
        ci = principle * ((1 + rate) ** time - 1)

        result_label.config(text=f"Simple Interest: {si:.2f}\nCompound Interest: {ci:.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers!")

# Window setup
root = tk.Tk()
root.title("Interest Calculator App")
root.geometry("400x400")

# Labels and Entries
tk.Label(root, text="Principal Amount").pack()
principle_entry = tk.Entry(root)
principle_entry.pack()

tk.Label(root, text="Time (years)").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Rate of Interest (%)").pack()
rate_entry = tk.Entry(root)
rate_entry.pack()

# Calculate button
tk.Button(root, text="Calculate", command=calculate_interest).pack(pady=10)

# Result display
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

root.mainloop()

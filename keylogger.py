import tkinter as tk
from datetime import datetime

LOG_FILE = "keystrokes.txt"

def log_key(event):
    key = event.keysym

    with open(LOG_FILE, "a") as file:
        file.write(f"{datetime.now()} - {key}\n")

    status.config(text=f"Last Key Pressed: {key}")

root = tk.Tk()
root.title("Keyboard Event Logger")
root.geometry("400x200")

label = tk.Label(
    root,
    text="Type inside this window.\nKeystrokes will be logged with your consent.",
    font=("Arial", 12)
)
label.pack(pady=20)

status = tk.Label(root, text="Press any key", font=("Arial", 12))
status.pack()

root.bind("<Key>", log_key)

root.mainloop()
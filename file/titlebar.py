import tkinter as tk

# Create main window
root = tk.Tk()

# Window title
root.title("My Python Application")

# Window size
root.geometry("600x400")

# Background color
root.configure(bg="lightblue")

# Title bar heading
title = tk.Label(
    root,
    text="Welcome to Python Programming",
    font=("Arial", 20, "bold"),
    bg="navy",
    fg="white",
    pady=15
)

title.pack(fill="x")

# Main content
message = tk.Label(
    root,
    text="This is my first Title Bar Program",
    font=("Arial", 16),
    bg="lightblue"
)

message.pack(pady=50)

# Run application
root.mainloop()
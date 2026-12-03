import customtkinter as ctk
from gui import TaskManagerApp

# Configure appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Create application
app = TaskManagerApp()


# Start GUI event loop
app.mainloop()

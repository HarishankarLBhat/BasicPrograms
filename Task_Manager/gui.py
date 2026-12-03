
import customtkinter as ctk

from tkinter import messagebox
from tkcalendar import DateEntry
from datetime import datetime

import task_manager
import storage


class TaskManagerApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Task Manager")
        self.geometry("1100x750")
        self.minsize(850, 600)

        self.current_view = "Dashboard"

        # Load saved tasks
        try:
            self.tasks = storage.load_tasks()

            # Validate basic task structure
            required_keys = {
                "id", "task", "category", "deadline", "completed"
            }

            for task in self.tasks:
                if not isinstance(task, dict):
                    raise ValueError("Invalid task record.")

                if not required_keys.issubset(task):
                    raise ValueError("A task is missing required fields.")

                if not isinstance(task["completed"], bool):
                    raise ValueError("Invalid completion status.")

                datetime.fromisoformat(task["deadline"])

        except (ValueError, TypeError) as error:
            messagebox.showerror(
                "Storage Error",
                f"Could not load tasks:\n{error}\n\n"
                "Your original JSON file has not been overwritten."
            )
            self.destroy()
            return

        # Main window layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_dashboard()

        self.refresh_dashboard()

    # ---------------- SIDEBAR ----------------

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        logo = ctk.CTkLabel(
            self.sidebar,
            text="TASK MANAGER",
            font=("Arial", 21, "bold")
        )

        logo.pack(pady=(35, 40))

        self.navigation_buttons = {}

        pages = [
            "Dashboard",
            "All Tasks",
            "Upcoming",
            "Overdue",
            "Completed"
        ]

        for page in pages:

            button = ctk.CTkButton(
                self.sidebar,
                text=page,
                anchor="w",
                command=lambda p=page: self.change_page(p)
            )

            button.pack(
                fill="x",
                padx=15,
                pady=7
            )

            self.navigation_buttons[page] = button

    # ---------------- DASHBOARD ----------------

    def create_dashboard(self):

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.main_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=25,
            pady=25
        )

        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(2, weight=1)

        # Top section
        self.header = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        self.header.grid_columnconfigure(0, weight=1)

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=("Arial", 30, "bold")
        )

        self.page_title.grid(
            row=0,
            column=0,
            sticky="w"
        )

        self.add_button = ctk.CTkButton(
            self.header,
            text="+ Add Task",
            width=130,
            command=self.open_add_window
        )

        self.add_button.grid(
            row=0,
            column=1,
            sticky="e"
        )

        # Statistics section
        self.stats_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        self.stats_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        for column in range(4):
            self.stats_frame.grid_columnconfigure(
                column,
                weight=1
            )

        self.stat_labels = {}

        statistics = [
            "Total",
            "Pending",
            "Completed",
            "Overdue"
        ]

        for index, name in enumerate(statistics):

            card = ctk.CTkFrame(
                self.stats_frame,
                corner_radius=12
            )

            card.grid(
                row=0,
                column=index,
                padx=5,
                sticky="ew"
            )

            title = ctk.CTkLabel(
                card,
                text=name,
                font=("Arial", 13)
            )

            title.pack(pady=(15, 5))

            value = ctk.CTkLabel(
                card,
                text="0",
                font=("Arial", 25, "bold")
            )

            value.pack(pady=(0, 15))

            self.stat_labels[name] = value

        # Task display area
        self.task_list_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            label_text="Your Tasks",
            corner_radius=12
        )

        self.task_list_frame.grid(
            row=2,
            column=0,
            sticky="nsew"
        )

    # ---------------- NAVIGATION ----------------

    def change_page(self, page):

        self.current_view = page

        self.page_title.configure(
            text=page
        )

        self.refresh_dashboard()

    # ---------------- STATISTICS ----------------

    def update_statistics(self):

        total = len(self.tasks)

        completed = sum(
            1 for task in self.tasks
            if task["completed"]
        )

        pending = total - completed

        overdue = sum(
            1 for task in self.tasks
            if not task["completed"]
            and datetime.fromisoformat(task["deadline"])
            < datetime.now()
        )

        values = {
            "Total": total,
            "Pending": pending,
            "Completed": completed,
            "Overdue": overdue
        }

        for name, value in values.items():

            self.stat_labels[name].configure(
                text=str(value)
            )

    # ---------------- REFRESH TASKS ----------------

    def refresh_dashboard(self):

        # Update statistics
        self.update_statistics()

        # Remove old task cards
        for widget in self.task_list_frame.winfo_children():
            widget.destroy()

        # Get filtered and sorted tasks
        visible_tasks = task_manager.get_tasks_for_view(
            self.tasks,
            self.current_view
        )

        if not visible_tasks:

            empty = ctk.CTkLabel(
                self.task_list_frame,
                text="No tasks found.",
                font=("Arial", 17),
                text_color="gray"
            )

            empty.pack(pady=60)
            return

        # Display task cards
        for task in visible_tasks:

            self.create_task_card(task)

    # ---------------- TASK CARD ----------------

    def create_task_card(self, task):

        card = ctk.CTkFrame(
            self.task_list_frame,
            corner_radius=12
        )

        card.pack(
            fill="x",
            padx=8,
            pady=8
        )

        deadline = datetime.fromisoformat(
            task["deadline"]
        )

        if task["completed"]:
            status = "COMPLETED"
            status_color = "#16A34A"

        elif deadline < datetime.now():
            status = "OVERDUE"
            status_color = "#DC2626"

        else:
            status = "PENDING"
            status_color = "#2563EB"

        # Task name
        name_label = ctk.CTkLabel(
            card,
            text=task["task"],
            font=("Arial", 17, "bold"),
            anchor="w"
        )

        name_label.pack(
            anchor="w",
            padx=15,
            pady=(12, 4)
        )

        # Category
        category_label = ctk.CTkLabel(
            card,
            text=f"Category: {task['category']}",
            text_color="gray"
        )

        category_label.pack(
            anchor="w",
            padx=15
        )

        # Deadline
        deadline_label = ctk.CTkLabel(
            card,
            text="Deadline: " + deadline.strftime(
                "%d %b %Y | %I:%M %p"
            )
        )

        deadline_label.pack(
            anchor="w",
            padx=15,
            pady=4
        )

        # Status
        status_label = ctk.CTkLabel(
            card,
            text=status,
            text_color=status_color,
            font=("Arial", 12, "bold")
        )

        status_label.pack(
            anchor="w",
            padx=15,
            pady=3
        )

        # Buttons
        button_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        button_frame.pack(
            anchor="e",
            padx=10,
            pady=(5, 10)
        )

        edit_button = ctk.CTkButton(
            button_frame,
            text="Edit",
            width=65,
            command=lambda t=task: self.open_edit_window(t)
        )

        edit_button.pack(
            side="left",
            padx=4
        )

        complete_button = ctk.CTkButton(
            button_frame,
            text="Reopen" if task["completed"] else "Complete",
            width=85,
            command=lambda t=task: self.complete_task(t["id"])
        )

        complete_button.pack(
            side="left",
            padx=4
        )

        delete_button = ctk.CTkButton(
            button_frame,
            text="Delete",
            width=70,
            fg_color="#B91C1C",
            hover_color="#991B1B",
            command=lambda t=task: self.remove_task(t["id"])
        )

        delete_button.pack(
            side="left",
            padx=4
        )

    # ---------------- ADD TASK ----------------

    def open_add_window(self):

        self.open_task_form()

    # ---------------- EDIT TASK ----------------

    def open_edit_window(self, task):

        self.open_task_form(task)

    # ---------------- TASK FORM ----------------

    def open_task_form(self, task=None):

        dialog = ctk.CTkToplevel(self)

        dialog.title(
            "Edit Task" if task else "Add Task"
        )

        dialog.geometry("420x510")
        dialog.resizable(False, False)

        dialog.transient(self)
        dialog.grab_set()

        title = ctk.CTkLabel(
            dialog,
            text="Edit Task" if task else "Add New Task",
            font=("Arial", 23, "bold")
        )

        title.pack(pady=20)

        # Task name
        ctk.CTkLabel(
            dialog,
            text="Task Name"
        ).pack(anchor="w", padx=30)

        name_entry = ctk.CTkEntry(
            dialog,
            width=350,
            placeholder_text="Enter task name"
        )

        name_entry.pack(pady=8)

        # Category
        ctk.CTkLabel(
            dialog,
            text="Category"
        ).pack(anchor="w", padx=30)

        category_menu = ctk.CTkOptionMenu(
            dialog,
            values=[
                "Academic",
                "Personal",
                "Work",
                "Health",
                "Other"
            ],
            width=350
        )

        category_menu.pack(pady=8)

        # Date
        ctk.CTkLabel(
            dialog,
            text="Deadline Date"
        ).pack(anchor="w", padx=30)

        date_picker = DateEntry(
            dialog,
            date_pattern="yyyy-mm-dd",
            width=35
        )

        date_picker.pack(pady=8)

        # Time
        ctk.CTkLabel(
            dialog,
            text="Deadline Time (24-hour format)"
        ).pack(anchor="w", padx=30)

        time_entry = ctk.CTkEntry(
            dialog,
            width=350,
            placeholder_text="HH:MM"
        )

        time_entry.pack(pady=8)

        # Load existing information when editing
        if task:

            name_entry.insert(
                0,
                task["task"]
            )

            category_menu.set(
                task["category"]
            )

            old_deadline = datetime.fromisoformat(
                task["deadline"]
            )

            date_picker.set_date(
                old_deadline.date()
            )

            time_entry.insert(
                0,
                old_deadline.strftime("%H:%M")
            )

        else:

            time_entry.insert(0, "09:00")

        # Save function
        def save():

            try:

                name = name_entry.get()
                category = category_menu.get()

                selected_date = date_picker.get_date()

                date_text = selected_date.strftime(
                    "%Y-%m-%d"
                )

                time_text = time_entry.get().strip()

                if task:

                    task_manager.update_task(
                        self.tasks,
                        task["id"],
                        name,
                        category,
                        date_text,
                        time_text
                    )

                else:

                    new_task = task_manager.create_task(
                        name,
                        category,
                        date_text,
                        time_text
                    )

                    self.tasks.append(new_task)

                storage.save_tasks(self.tasks)

                self.refresh_dashboard()

                dialog.destroy()

            except ValueError as error:

                messagebox.showerror(
                    "Invalid Input",
                    str(error),
                    parent=dialog
                )

            except OSError as error:

                messagebox.showerror(
                    "Storage Error",
                    f"Could not save your task:\n{error}",
                    parent=dialog
                )

        save_button = ctk.CTkButton(
            dialog,
            text="Save Task",
            width=200,
            command=save
        )

        save_button.pack(pady=25)

    # ---------------- COMPLETE TASK ----------------

    def complete_task(self, task_id):

        task_manager.toggle_completion(
            self.tasks,
            task_id
        )

        self.save_and_refresh()

    # ---------------- DELETE TASK ----------------

    def remove_task(self, task_id):

        confirm = messagebox.askyesno(
            "Delete Task",
            "Are you sure you want to delete this task?",
            parent=self
        )

        if confirm:

            task_manager.delete_task(
                self.tasks,
                task_id
            )

            self.save_and_refresh()

    # ---------------- SAVE AND REFRESH ----------------

    def save_and_refresh(self):

        try:
            storage.save_tasks(self.tasks)
            self.refresh_dashboard()

        except OSError as error:

            messagebox.showerror(
                "Storage Error",
                f"Could not save changes:\n{error}"
            )
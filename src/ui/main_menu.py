import tkinter as tk
from tkinter import ttk

from simulator import SimulatorDataSource
from ui.dashboard import Dashboard


class MainMenu:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Vehicle Diagnostics System")
        self.root.geometry("1000x700")
        self.root.configure(bg="#0F172A")

        # Header
        self.header = tk.Frame(
            self.root,
            bg="#1E293B",
            height=120
        )
        self.header.pack(fill="x")

        self.title_label = tk.Label(
            self.header,
            text="VEHICLE DIAGNOSTICS SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1E293B",
            fg="white"
        )
        self.title_label.pack(pady=(30, 5))

        self.subtitle_label = tk.Label(
            self.header,
            text="VEHICLE MONITORING SYSTEM",
            font=("Arial", 10),
            bg="#1E293B",
            fg="#CBD5E1"
        )
        self.subtitle_label.pack()

        # Main Content
        self.vehicle_label = tk.Label(
            self.root,
            text="SELECT YOUR VEHICLE",
            font=("Arial", 12, "bold"),
            bg="#0F172A",
            fg="#94A3B8"
        )
        self.vehicle_label.pack(pady=(100, 15))

        self.vehicles = [
            "Honda",
            "Toyota",
            "BMW",
            "Mercedes-Benz",
            "Mazda"
        ]

        self.vehicle_selection = ttk.Combobox(
            self.root,
            values=self.vehicles,
            state="readonly",
            font=("Arial", 12),
            width=25
        )

        self.vehicle_selection.set("Honda")
        self.vehicle_selection.pack(pady=10)

        # Start Button
        self.start_button = tk.Button(
            self.root,
            text="START MONITORING",
            font=("Arial", 13, "bold"),
            bg="#38BDF8",
            fg="#0F172A",
            activebackground="#0EA5E9",
            activeforeground="white",
            width=22,
            relief="flat",
            command=self.start_monitoring
        )
        self.start_button.pack(pady=35)

        # Bottom Menu
        self.bottom_frame = tk.Frame(
            self.root,
            bg="#0F172A"
        )
        self.bottom_frame.pack(side="bottom", pady=35)

        self.settings_button = tk.Button(
            self.bottom_frame,
            text="SETTINGS",
            command=self.open_settings,
            font=("Arial", 10, "bold"),
            bg="#1E293B",
            fg="white",
            activebackground="#334155",
            activeforeground="white",
            width=15,
            relief="flat"
        )
        self.settings_button.pack(side="left", padx=10)

        self.about_button = tk.Button(
            self.bottom_frame,
            text="ABOUT",
            command=self.open_about,
            font=("Arial", 10, "bold"),
            bg="#1E293B",
            fg="white",
            activebackground="#334155",
            activeforeground="white",
            width=15,
            relief="flat"
        )
        self.about_button.pack(side="left", padx=10)

        self.root.mainloop()

    def open_settings(self):

        settings_window = tk.Toplevel(self.root)

        settings_window.title("Settings")
        settings_window.geometry("400x300")
        settings_window.configure(bg="#0F172A")

        title = tk.Label(
            settings_window,
            text="SETTINGS",
            font=("Arial", 18, "bold"),
            bg="#1E293B",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        message = tk.Label(
            settings_window,
            text="Application settings will be available here.",
            font=("Arial", 10),
            bg="#0F172A",
            fg="#CBD5E1"
        )
        message.pack(pady=50)

    def open_about(self):

        about_window = tk.Toplevel(self.root)

        about_window.title("About")
        about_window.geometry("450x350")
        about_window.configure(bg="#0F172A")

        title = tk.Label(
            about_window,
            text="ABOUT",
            font=("Arial", 18, "bold"),
            bg="#1E293B",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        description = tk.Label(
            about_window,
            text=(
                "VEHICLE DIAGNOSTICS SYSTEM\n\n"
                "A vehicle monitoring and diagnostics project.\n\n"
                "Features planned:\n"
                "- Vehicle data monitoring\n"
                "- OBD-II communication\n"
                "- Diagnostic trouble codes\n"
                "- CAN Bus data analysis\n\n"
                "Version 0.1"
            ),
            font=("Arial", 10),
            bg="#0F172A",
            fg="#CBD5E1",
            justify="center"
        )
        description.pack(pady=35)


    def start_monitoring(self):

        selected_make = self.vehicle_selection.get()

        simulator = SimulatorDataSource(selected_make)

        for widget in self.root.winfo_children():
            widget.destroy()

        Dashboard(self.root, simulator)


if __name__ == "__main__":
    MainMenu()
import tkinter as tk

class Dashboard:

    def __init__(self, root, simulator, on_back):
        self.root = root
        self.simulator = simulator
        self.keys_pressed = set()
        self.root.bind("<KeyPress>", self.key_press)
        self.root.bind("<KeyRelease>", self.key_release)
        self.on_back = on_back
        self.after_id = None

        self.frame = tk.Frame(
            self.root,
            bg="#0F172A"
        )
        self.frame.pack(fill="both", expand=True)

        self.header_frame = tk.Frame(
            self.frame,
            bg="#1E293B",
            height=80
        )
        self.header_frame.pack(fill="x")

        self.title_label = tk.Label(
            self.header_frame,
            text="VEHICLE DIAGNOSTICS SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1E293B",
            fg="white"
        )
        self.vehicle_label = tk.Label(
            self.header_frame,
            text=f"{self.simulator.get_vehicle_data().make} | Vehicle Monitoring",
            font=("Arial", 10),
            bg="#1E293B",
            fg="#CBD5E1"
        )
        self.vehicle_label.pack()
        self.title_label.pack(pady=20)

        self.back_button = tk.Button(
        self.header_frame,
        text="BACK TO MENU",
        font=("Arial", 9, "bold"),
        bg="#334155",
        fg="white",
        activebackground="#475569",
        activeforeground="white",
        relief="flat",
        command=self.back_to_menu
        )

        self.back_button.pack(side="left", padx=15, pady=10)

        self.performance_frame = tk.Frame(
            self.frame,
            bg="#0F172A"
        )
        self.performance_frame.pack(fill="both", expand=True)
        self.performance_frame.columnconfigure(0, weight=1)
        self.performance_frame.columnconfigure(1, weight=1)
        self.performance_frame.columnconfigure(2, weight=1)

        self.root.title("Vehicle Diagnostics System")
        self.root.geometry("1000x700")

        self.rpm_frame = tk.Frame(
            self.performance_frame,
            bg="#1E293B",
            width=430,
            height=430
        )
        self.rpm_frame.grid(row=0, column=0,columnspan=2, sticky="nsew", padx=15, pady=15)

        self.rpm_title = tk.Label(
            self.rpm_frame,
            text="ENGINE RPM",
            font=("Arial", 12, "bold"),
            bg="#1E293B",
            fg="#94A3B8"
        )
        self.rpm_title.pack(pady=10)

        self.rpm_value = tk.Label(
            self.rpm_frame,
            text="2500",
            font=("Arial", 32, "bold"),
            bg="#1E293B",
            fg="#38BDF8"
        )
        self.rpm_value.pack(pady=5)


        self.speed_frame = tk.Frame(
            self.performance_frame,
            bg="#1E293B",
            width=430,
            height=230
        )
        self.speed_frame.grid(row=0, column=2, sticky="nsew", padx=15, pady=15)

        self.speed_title = tk.Label(
            self.speed_frame,
            text="VEHICLE SPEED",
            font=("Arial", 12, "bold"),
            bg="#1E293B",
            fg="#94A3B8"
        )
        self.speed_title.pack(pady=10)

        self.speed_value = tk.Label(
            self.speed_frame,
            text="80",
            font=("Arial", 32, "bold"),
            bg="#1E293B",
            fg="#38BDF8"
        )
        self.speed_value.pack(pady=5)


        self.gear_frame = tk.Frame(
            self.performance_frame,
            bg="#1E293B",
            width=430,
            height=230
        )
        self.gear_frame.grid(row=1, column=0, sticky="nsew", padx=15, pady=15)
        
        self.gear_title = tk.Label(
            self.gear_frame,
            text="GEAR",
            font=("Arial", 12, "bold"),
            bg="#1E293B",
            fg="#94A3B8"
        )
        self.gear_title.pack(pady=10)
        
        self.gear_value = tk.Label(
            self.gear_frame,
            text="4",
            font=("Arial", 32, "bold"),
            bg="#1E293B",
            fg="#38BDF8"
        )
        self.gear_value.pack(pady=5)


        self.fuel_frame = tk.Frame(
            self.performance_frame,
            bg="#1E293B",
            width=430,
            height=230
        )
        self.fuel_frame.grid(row=1, column=1, sticky="nsew", padx=15, pady=15)
                
        self.fuel_title = tk.Label(
            self.fuel_frame,
            text="FUEL",
            font=("Arial", 12, "bold"),
            bg="#1E293B",
            fg="#94A3B8"
        )
        self.fuel_title.pack(pady=10)
                
        self.fuel_value = tk.Label(
            self.fuel_frame,
            text="40",
            font=("Arial", 32, "bold"),
            bg="#1E293B",
            fg="#38BDF8"
        )
        self.fuel_value.pack(pady=5)


        self.temp_frame = tk.Frame(
            self.performance_frame,
            bg="#1E293B",
            width=430,
            height=230
        )
        self.temp_frame.grid(row=1, column=2, sticky="nsew", padx=15, pady=15)
                
        self.temp_title = tk.Label(
            self.temp_frame,
            text="TEMPERATURE",
            font=("Arial", 12, "bold"),
            bg="#1E293B",
            fg="#94A3B8"
        )
        self.temp_title.pack(pady=10)
                
        self.temp_value = tk.Label(
            self.temp_frame,
            text="90",
            font=("Arial", 32, "bold"),
            bg="#1E293B",
            fg="#38BDF8"
        )
        self.temp_value.pack(pady=5)

        self.update_values()


    def update_values(self):

        vehicle = self.simulator.get_vehicle_data()
        vehicle.is_accelerating = "w" in self.keys_pressed
        vehicle.is_braking = "s" in self.keys_pressed

        self.simulator.accelerate()

        self.rpm_value.config(text=str(vehicle.rpm))
        self.speed_value.config(text=f"{vehicle.speed:.1f}")
        self.gear_value.config(text=str(vehicle.gear))
        self.fuel_value.config(text=str(vehicle.fuel_level))
        self.temp_value.config(text=str(vehicle.temperature))

        self.after_id = self.root.after(100, self.update_values)

    def key_press(self, event):

        key = event.keysym.lower()

        if key not in self.keys_pressed:
            self.keys_pressed.add(key)

            if key == "e":
                self.simulator.shift_up()

            elif key == "q":
                self.simulator.shift_down()


    def key_release(self, event):

        key = event.keysym.lower()
        self.keys_pressed.discard(key)

    def back_to_menu(self):

        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        self.root.unbind("<KeyPress>")
        self.root.unbind("<KeyRelease>")

        self.frame.destroy()

        self.on_back()

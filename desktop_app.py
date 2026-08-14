import tkinter as tk
from tkinter import messagebox
from backend.database import initialize_database, get_price_list_from_db
from backend.estimator_logic import get_rate, calculate_total_price


def run_gui():
    # Initialize database and fetch prices
    initialize_database()
    price_list = get_price_list_from_db()

    # Create the main application window
    root = tk.Tk()
    root.title("Construction Estimator")
    root.geometry("400x350")
    root.resizable(False, False)

    # Title Label
    tk.Label(root, text="Construction Estimator", font=("Arial", 16, "bold")).pack(pady=15)

    # Project Type Selection
    tk.Label(root, text="Select Project Type:", font=("Arial", 11)).pack(anchor="w", padx=30)

    selected_type = tk.StringVar(root)
    services = list(price_list.keys())
    selected_type.set(services[0] if services else "")  # Set default selection

    dropdown = tk.OptionMenu(root, selected_type, *services)
    dropdown.config(font=("Arial", 10))
    dropdown.pack(fill="x", padx=30, pady=5)

    # Surface Area Input
    tk.Label(root, text="Surface Area (sq ft):", font=("Arial", 11)).pack(anchor="w", padx=30)
    sq_ft_entry = tk.Entry(root, font=("Arial", 11))
    sq_ft_entry.pack(fill="x", padx=30, pady=5)

    # Result Display Label
    result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="#2e7d32")
    result_label.pack(pady=15)

    # Calculation Handler
    def on_calculate():
        try:
            # Defensive validation matching your earlier logic
            raw_input = sq_ft_entry.get().strip()
            if not raw_input:
                raise ValueError("Input cannot be empty.")

            sq_ft = float(raw_input)
            if sq_ft <= 0:
                raise ValueError("Must be greater than zero.")

            project_type = selected_type.get()
            rate = get_rate(project_type, price_list)

            if rate:
                total_price = calculate_total_price(rate, project_type, sq_ft)
                result_label.config(text=f"Estimated Price: CHF {total_price:.2f}")
            else:
                messagebox.showerror("Error", "Unknown project type selected.")

        except ValueError as e:
            messagebox.showerror("Invalid Input", f"Please enter a valid number for surface area.\n({e})")

    # Calculate Button
    calc_button = tk.Button(root, text="Calculate Estimate", font=("Arial", 11, "bold"), bg="#1976d2", fg="white",
                            command=on_calculate)
    calc_button.pack(fill="x", padx=30, pady=10)

    # Start the application loop
    root.mainloop()


if __name__ == "__main__":
    run_gui()
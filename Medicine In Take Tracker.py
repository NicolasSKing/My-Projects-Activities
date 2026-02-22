import json
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox

# --- File Handling ---
def load_medicines():
    try:
        with open("medicines.json", "r") as file:
            meds = json.load(file)
    except FileNotFoundError:
        return []
    # Backfill missing fields for legacy entries
    changed = False
    for m in meds:
        if "dosage" not in m:
            m["dosage"] = "N/A"; changed = True
        if "name" not in m:
            m["name"] = "Unknown"; changed = True
        if "date" not in m:
            m["date"] = "N/A"; changed = True
        if "time" not in m:
            m["time"] = "N/A"; changed = True
    if changed:
        save_medicines(meds)
    return meds

def save_medicines(medicines):
    with open("medicines.json", "w") as file:
        json.dump(medicines, file, indent=4)

# --- GUI App ---
class MedicineTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💊 Medicine Tracker")
        self.root.geometry("750x550")
        self.root.configure(bg="#1e1e2f")

        self.medicines = load_medicines()

        # Title
        title_label = tk.Label(root, text="Medicine Tracker",
                               font=("Arial", 22, "bold"),
                               bg="#1e1e2f", fg="#ffcc00")
        title_label.pack(pady=15)

        # Frame for inputs
        input_frame = tk.Frame(root, bg="#2e2e3f", bd=5, relief="ridge")
        input_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(input_frame, text="Medicine Name:", font=("Arial", 12),
                 bg="#2e2e3f", fg="white").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.name_entry = tk.Entry(input_frame, font=("Arial", 12), width=25)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Date (MM,DD,YYYY):", font=("Arial", 12),
                 bg="#2e2e3f", fg="white").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.date_entry = tk.Entry(input_frame, font=("Arial", 12), width=25)
        self.date_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Time (HH:MM AM/PM):", font=("Arial", 12),
                 bg="#2e2e3f", fg="white").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.time_entry = tk.Entry(input_frame, font=("Arial", 12), width=25)
        self.time_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Dosage (e.g., 500 mg or 2 pills):", font=("Arial", 12),
                 bg="#2e2e3f", fg="white").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.dosage_entry = tk.Entry(input_frame, font=("Arial", 12), width=25)
        self.dosage_entry.grid(row=3, column=1, padx=5, pady=5)

        # Buttons
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack(pady=10)

        add_btn = tk.Button(button_frame, text="➕ Add Medicine", command=self.add_medicine,
                            font=("Arial", 12, "bold"), bg="#33c4ff", fg="black", width=18)
        add_btn.grid(row=0, column=0, padx=10)

        remove_btn = tk.Button(button_frame, text="❌ Remove Medicine", command=self.remove_medicine,
                               font=("Arial", 12, "bold"), bg="#ff5733", fg="white", width=18)
        remove_btn.grid(row=0, column=1, padx=10)

        exit_btn = tk.Button(button_frame, text="🚪 Exit", command=root.quit,
                             font=("Arial", 12, "bold"), bg="#c70039", fg="white", width=18)
        exit_btn.grid(row=0, column=2, padx=10)

        # Medicine List
        self.listbox = tk.Listbox(root, font=("Consolas", 12), width=90, height=15,
                                  bg="#2e2e3f", fg="white", selectbackground="#ffcc00")
        self.listbox.pack(pady=15)
        self.refresh_list()

    def add_medicine(self):
        name = self.name_entry.get().strip()
        date = self.date_entry.get().strip()
        time_str = self.time_entry.get().strip()
        dosage = self.dosage_entry.get().strip()

        if not name or not date or not time_str or not dosage:
            messagebox.showerror("Error", "Please fill all fields, including dosage.")
            return

        try:
            datetime.strptime(date, "%m,%d,%Y")
            t_obj = datetime.strptime(time_str, "%I:%M %p")
            t_am_pm = t_obj.strftime("%I:%M %p")

            self.medicines.append({
                "name": name,
                "date": date,
                "time": t_am_pm,
                "dosage": dosage
            })
            save_medicines(self.medicines)
            self.refresh_list()
            messagebox.showinfo("Success", f"{name} scheduled for {date} at {t_am_pm}, dosage: {dosage} added.")
        except ValueError:
            messagebox.showerror("Error", "Invalid date or time format.\nExample: 02,14,2025 and 02:30 PM")

    def remove_medicine(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a medicine to remove.")
            return

        index = selection[0]
        med = self.medicines[index]
        self.medicines.pop(index)
        save_medicines(self.medicines)
        self.refresh_list()
        messagebox.showinfo("Removed", f"{med['name']} removed.")

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        if self.medicines:
            for med in self.medicines:
                name = med.get("name", "Unknown")
                date = med.get("date", "N/A")
                time_ = med.get("time", "N/A")
                dosage = med.get("dosage", "N/A")
                self.listbox.insert(
                    tk.END,
                    f"💊 {name} | Date: {date} | Time: {time_} | Dosage: {dosage}"
                )
        else:
            self.listbox.insert(tk.END, "No medicines added yet.")

# --- Run App ---
root = tk.Tk()
app = MedicineTrackerApp(root)
root.mainloop()

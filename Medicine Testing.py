import json
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

# ---------------- MEDICINE & VITAMIN DICTIONARY ----------------
MEDICINE_DICT = {
    "Paracetamol": "Pain reliever / Fever",
    "Ibuprofen": "Anti-inflammatory",
    "Amoxicillin": "Antibiotic",
    "Vitamin C": "Immune support",
    "Vitamin D": "Bone health",
    "Vitamin B-Complex": "Energy support",
    "Cetirizine": "Allergy relief"
}

# ---------------- FILE HANDLING ----------------
def load_medicines():
    try:
        with open("medicines.json", "r") as file:
            meds = json.load(file)
    except FileNotFoundError:
        return []

    # Backfill missing fields (for old data)
    changed = False
    for m in meds:
        if "name" not in m:
            m["name"] = "Unknown"; changed = True
        if "date" not in m:
            m["date"] = "N/A"; changed = True
        if "time" not in m:
            m["time"] = "N/A"; changed = True
        if "dosage" not in m:
            m["dosage"] = "N/A"; changed = True

    if changed:
        save_medicines(meds)
    return meds


def save_medicines(medicines):
    with open("medicines.json", "w") as file:
        json.dump(medicines, file, indent=4)


# ---------------- GUI APPLICATION ----------------
class MedicineTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💊 Medicine Tracker")
        self.root.geometry("780x600")
        self.root.configure(bg="#1e1e2f")

        self.medicines = load_medicines()

        # ---------------- TITLE ----------------
        tk.Label(root, text="Medicine Tracker",
                 font=("Arial", 22, "bold"),
                 bg="#1e1e2f", fg="#ffcc00").pack(pady=10)

        # ---------------- SEARCH BAR ----------------
        search_frame = tk.Frame(root, bg="#1e1e2f")
        search_frame.pack(pady=5)

        tk.Label(search_frame, text="Search Medicine:",
                 font=("Arial", 12),
                 bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=5)

        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), width=25)
        self.search_entry.grid(row=0, column=1, padx=5)

        tk.Button(search_frame, text="🔍 Search",
                  command=self.search_medicine,
                  font=("Arial", 11, "bold")).grid(row=0, column=2, padx=5)

        tk.Button(search_frame, text="🔄 Show All",
                  command=self.refresh_list,
                  font=("Arial", 11, "bold")).grid(row=0, column=3, padx=5)

        # ---------------- INPUT FRAME ----------------
        input_frame = tk.Frame(root, bg="#2e2e3f", bd=5, relief="ridge")
        input_frame.pack(pady=10, padx=20, fill="x")

        labels = ["Medicine Name:", "Date (MM,DD,YYYY):",
                  "Time (HH:MM AM/PM):", "Dosage:"]
        self.entries = []

        for i, text in enumerate(labels):
            tk.Label(input_frame, text=text,
                     font=("Arial", 12),
                     bg="#2e2e3f", fg="white").grid(row=i, column=0, padx=5, pady=5, sticky="e")

            entry = tk.Entry(input_frame, font=("Arial", 12), width=25)
            entry.grid(row=i, column=1, padx=5, pady=5)
            self.entries.append(entry)

        self.name_entry, self.date_entry, self.time_entry, self.dosage_entry = self.entries

        # ---------------- BUTTONS ----------------
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="➕ Add Medicine",
                  command=self.add_medicine,
                  font=("Arial", 12, "bold"),
                  bg="#33c4ff", width=18).grid(row=0, column=0, padx=8)

        tk.Button(button_frame, text="✏️ Update Medicine",
                  command=self.update_medicine,
                  font=("Arial", 12, "bold"),
                  bg="#ffd966", width=18).grid(row=0, column=1, padx=8)

        tk.Button(button_frame, text="❌ Remove Medicine",
                  command=self.remove_medicine,
                  font=("Arial", 12, "bold"),
                  bg="#ff5733", fg="white", width=18).grid(row=0, column=2, padx=8)

        tk.Button(button_frame, text="🚪 Exit",
                  command=root.quit,
                  font=("Arial", 12, "bold"),
                  bg="#c70039", fg="white", width=18).grid(row=0, column=3, padx=8)

        # ---------------- LISTBOX ----------------
        self.listbox = tk.Listbox(root, font=("Consolas", 12),
                                  width=95, height=15,
                                  bg="#2e2e3f", fg="white",
                                  selectbackground="#ffcc00")
        self.listbox.pack(pady=15)

        self.listbox.bind("<<ListboxSelect>>", self.fill_entries)
        self.refresh_list()

    # ---------------- FUNCTIONS ----------------
    def add_medicine(self):
        name, date, time_str, dosage = [e.get().strip() for e in self.entries]

        if not all([name, date, time_str, dosage]):
            messagebox.showerror("Error", "Please fill all fields.")
            return

        try:
            datetime.strptime(date, "%m,%d,%Y")
            t = datetime.strptime(time_str, "%I:%M %p").strftime("%I:%M %p")

            self.medicines.append({
                "name": name,
                "date": date,
                "time": t,
                "dosage": dosage
            })

            save_medicines(self.medicines)
            self.refresh_list()
            messagebox.showinfo("Success", "Medicine added successfully.")

        except ValueError:
            messagebox.showerror("Error", "Invalid date or time format.")

    def update_medicine(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Select a medicine to update.")
            return

        index = selection[0]
        name, date, time_str, dosage = [e.get().strip() for e in self.entries]

        try:
            datetime.strptime(date, "%m,%d,%Y")
            t = datetime.strptime(time_str, "%I:%M %p").strftime("%I:%M %p")

            self.medicines[index] = {
                "name": name,
                "date": date,
                "time": t,
                "dosage": dosage
            }

            save_medicines(self.medicines)
            self.refresh_list()
            messagebox.showinfo("Updated", "Medicine updated successfully.")

        except ValueError:
            messagebox.showerror("Error", "Invalid date or time format.")

    def remove_medicine(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Select a medicine to remove.")
            return

        self.medicines.pop(selection[0])
        save_medicines(self.medicines)
        self.refresh_list()

    def search_medicine(self):
        keyword = self.search_entry.get().lower()
        self.listbox.delete(0, tk.END)

        found = False

        for med, info in MEDICINE_DICT.items():
            if keyword in med.lower():
                self.listbox.insert(tk.END, f"📖 {med} - {info}")
                found = True

        for med in self.medicines:
            if keyword in med["name"].lower():
                self.listbox.insert(
                    tk.END,
                    f"💊 {med['name']} | {med['date']} | {med['time']} | {med['dosage']}"
                )
                found = True

        if not found:
            self.listbox.insert(tk.END, "No matching medicine found.")

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        if not self.medicines:
            self.listbox.insert(tk.END, "No medicines added yet.")
            return

        for med in self.medicines:
            self.listbox.insert(
                tk.END,
                f"💊 {med['name']} | Date: {med['date']} | Time: {med['time']} | Dosage: {med['dosage']}"
            )

    def fill_entries(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return

        index = selection[0]
        if index >= len(self.medicines):
            return

        med = self.medicines[index]
        self.name_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)
        self.dosage_entry.delete(0, tk.END)

        self.name_entry.insert(0, med["name"])
        self.date_entry.insert(0, med["date"])
        self.time_entry.insert(0, med["time"])
        self.dosage_entry.insert(0, med["dosage"])


# ---------------- RUN APP ----------------
root = tk.Tk()
app = MedicineTrackerApp(root)
root.mainloop()
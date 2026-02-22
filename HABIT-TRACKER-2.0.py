import json
from datetime import date, timedelta
import tkinter as tk
from tkinter import messagebox, ttk

FILE = "habits.json"

# --- File Handling ---
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        messagebox.showwarning("Warning", "habits.json is corrupted. Starting with empty data.")
        return {}

def save_data(data):
    try:
        with open(FILE, "w") as f:
            json.dump(data, f, indent=2)
    except OSError:
        messagebox.showerror("Error", "Could not save data.")

# --- GUI App ---
class HabitTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌱 Habit Tracker")
        self.root.geometry("700x600")
        self.root.configure(bg="#1e1e2f")

        self.data = load_data()

        # Title
        title_label = tk.Label(root, text="Habit Tracker", font=("Arial", 22, "bold"),
                               bg="#1e1e2f", fg="#ffcc00")
        title_label.pack(pady=15)

        # Input frame
        input_frame = tk.Frame(root, bg="#2e2e3f", bd=5, relief="ridge")
        input_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(input_frame, text="Habit Name:", font=("Arial", 12),
                 bg="#2e2e3f", fg="white").grid(row=0, column=0, padx=5, pady=5)
        self.habit_entry = tk.Entry(input_frame, font=("Arial", 12), width=30)
        self.habit_entry.grid(row=0, column=1, padx=5, pady=5)

        # Buttons
        button_frame = tk.Frame(root, bg="#1e1e2f")
        button_frame.pack(pady=10)

        add_btn = tk.Button(button_frame, text="➕ Add Habit", command=self.add_habit,
                            font=("Arial", 12, "bold"), bg="#33c4ff", fg="black", width=15)
        add_btn.grid(row=0, column=0, padx=10)

        complete_btn = tk.Button(button_frame, text="✅ Complete Habit", command=self.complete_habit,
                                 font=("Arial", 12, "bold"), bg="#28a745", fg="white", width=15)
        complete_btn.grid(row=0, column=1, padx=10)

        remove_btn = tk.Button(button_frame, text="❌ Remove Habit", command=self.remove_habit,
                               font=("Arial", 12, "bold"), bg="#ff5733", fg="white", width=15)
        remove_btn.grid(row=0, column=2, padx=10)

        exit_btn = tk.Button(button_frame, text="🚪 Exit", command=self.exit_app,
                             font=("Arial", 12, "bold"), bg="#c70039", fg="white", width=15)
        exit_btn.grid(row=0, column=3, padx=10)

        # Habit list
        self.listbox = tk.Listbox(root, font=("Consolas", 12), width=90, height=15,
                                  bg="#2e2e3f", fg="white", selectbackground="#ffcc00")
        self.listbox.pack(pady=15)

        # Progress bar
        self.progress = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(root, variable=self.progress, maximum=100)
        self.progress_bar.pack(pady=10, fill="x", padx=20)

        # Stats label
        self.stats_label = tk.Label(root, text="", font=("Arial", 12),
                                    bg="#1e1e2f", fg="#ffcc00")
        self.stats_label.pack(pady=10)

        self.refresh_list()

    def add_habit(self):
        h = self.habit_entry.get().strip()
        if not h:
            messagebox.showerror("Error", "Please enter a habit name.")
            return
        if h in self.data:
            messagebox.showwarning("Warning", "Habit already exists.")
        else:
            self.data[h] = {"last_done": None, "streak": 0}
            save_data(self.data)
            self.refresh_list()
            messagebox.showinfo("Success", f"Habit '{h}' added.")
        self.habit_entry.delete(0, tk.END)

    def complete_habit(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a habit to complete.")
            return
        h = list(self.data.keys())[selection[0]]
        today = str(date.today())
        last_done = self.data[h]["last_done"]

        if last_done == today:
            messagebox.showinfo("Info", f"You already completed '{h}' today!")
        else:
            # Check streak
            if last_done == str(date.today() - timedelta(days=1)):
                self.data[h]["streak"] += 1
            else:
                self.data[h]["streak"] = 1
            self.data[h]["last_done"] = today
            save_data(self.data)
            self.refresh_list()
            messagebox.showinfo("Completed", f"'{h}' marked as done today!")

    def remove_habit(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a habit to remove.")
            return
        h = list(self.data.keys())[selection[0]]
        del self.data[h]
        save_data(self.data)
        self.refresh_list()
        messagebox.showinfo("Removed", f"Habit '{h}' removed.")

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        if self.data:
            for h, info in self.data.items():
                last_done = info["last_done"] if info["last_done"] else "Never"
                streak = info.get("streak", 0)
                display_text = f"🌱 {h} | Last done: {last_done} | Streak: {streak} days"
                self.listbox.insert(tk.END, display_text)

                # Color coding
                if info["last_done"] == str(date.today()):
                    self.listbox.itemconfig(tk.END, fg="lightgreen")
                else:
                    self.listbox.itemconfig(tk.END, fg="tomato")
        else:
            self.listbox.insert(tk.END, "No habits yet.")

        self.update_progress()
        self.update_stats()

    def update_progress(self):
        total = len(self.data)
        done_today = sum(1 for h in self.data.values() if h["last_done"] == str(date.today()))
        self.progress.set((done_today / total) * 100 if total else 0)

    def update_stats(self):
        total = len(self.data)
        done_today = sum(1 for h in self.data.values() if h["last_done"] == str(date.today()))
        longest_streak = max((h.get("streak", 0) for h in self.data.values()), default=0)
        self.stats_label.config(text=f"Total habits: {total} | Done today: {done_today} | Longest streak: {longest_streak} days")

    def exit_app(self):
        save_data(self.data)
        self.root.quit()

# --- Run App ---
root = tk.Tk()
app = HabitTrackerApp(root)
root.mainloop()

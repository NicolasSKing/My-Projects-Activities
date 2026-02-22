import json
from datetime import date

FILE = "habits.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}   
    except json.JSONDecodeError:
        print("Error: habits.json is corrupted. Starting with empty data.")
        return {}

def save_data(data):
    try:
        with open(FILE, "w") as f:
            json.dump(data, f, indent=2)
    except OSError:
        print("Error: Could not save data.")

def complete_habit(data, habit):
    today = str(date.today())
    data[habit]["last_done"] = today
    print(f"Completed '{habit}' today!")

def show_habits(data):
    if not data:
        print("No habits yet.")
        return

    print("\n--- YOUR HABITS ---")
    for h, info in data.items():
        print(f"- {h} (last done: {info['last_done']})")

def main():
    data = load_data()

    while True:
        print("\nTRACK YOUR HABITS!")
        print("1. Add habit")
        print("2. Complete habit")
        print("3. View habits")
        print("4. Remove habit")
        print("5. Exit")

        choice = input("Choose: ")
        if choice == "1":
            h = input("Habit name: ").strip()
            if h in data:
                print("Habit already exists.")
            else:
                data[h] = {"last_done": None}
                print("Habit added.")
        elif choice == "2":
            if not data:
                print("No habits available.")
            else:
                print("\nYour habits:")
                for k in data:
                    print("- " + k)
                h = input("Which habit did you complete? ").strip()
                if h in data:
                    complete_habit(data, h)
                else:
                    print("Habit not found.")
        elif choice == "3":
            show_habits(data)
        elif choice == "4":
            if not data:
                print("No habits to remove.")
            else:
                print("\nYour habits:")
                for k in data:
                    print("- " + k)
                h = input("Which habit to remove? ").strip()
                if h in data:
                    del data[h]
                    print("Habit removed.")
                else:
                    print("Habit not found.")
        elif choice == "5":
            save_data(data)
            print("Progress saved. Goodbye!")
            break
        else:
            print("Invalid option.")

        save_data(data)
main()



import json
from datetime import datetime

def load_medicines():
    try:
        with open("medicines.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_medicines(medicines):
    with open("medicines.json", "w") as file:
        json.dump(medicines, file, indent=4)

def medicine_tracker():
    medicines = load_medicines()

    while True:
        print("\n--- Medicine Tracker ---")
        print("1. Add medicine")
        print("2. Remove medicine")
        print("3. View medicines")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter medicine name: ")
            date = input("Enter intake date (MM,DD,YYYY): ")
            t_str = input("Enter intake time (HH:MM AM/PM): ")
            try:
                datetime.strptime(date, "%m,%d,%Y")
                t_obj = datetime.strptime(t_str, "%I:%M %p")
                t_am_pm = t_obj.strftime("%I:%M %p")

                medicines.append({"name": name, "date": date, "time": t_am_pm})
                save_medicines(medicines)
                print(f"\n{name} scheduled for {date} at {t_am_pm} added.")
            except ValueError:
                print("Invalid date or time format. Please try again (e.g., 02:30 PM).")

        elif choice == "2":
            name = input("Enter medicine name to remove: ")
            found = False
            for med in medicines:
                if med["name"].lower() == name.lower():
                    medicines.remove(med)
                    save_medicines(medicines)
                    print(f"\n{name} removed.")
                    found = True
                    break
            if not found:
                print("Medicine not found.")

        elif choice == "3":
            if medicines:
                print("\nMedicines schedule:")
                for med in medicines:
                    print(f"- {med['name']} on {med['date']} at {med['time']}")
            else:
                print("No medicines added yet.")

        elif choice == "4":
            save_medicines(medicines)
            print("Exiting Medicine Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

medicine_tracker()


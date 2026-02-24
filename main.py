from plant_manager import load_plants, water_plant, water_by_species, generate_daily_plan
from calculations import calculate_days_passed, check_priority


def main():
    plants = load_plants()

    try:
        current_day = int(input("Enter Current Day (1-30): "))
        if current_day < 1 or current_day > 30:
            raise ValueError
    except ValueError:
        print("Invalid day.")
        return

    high_priority = []
    medium_priority = []
    attention_today = []

    print("\nPlant Status:\n")

    for plant in plants:
        days_passed = calculate_days_passed(current_day, plant["last_watered_day"])
        priority = check_priority(days_passed, plant["water_interval"])

        print(f"{plant['plant_id']} - {plant['species']} → {priority}")

        if priority == "High":
            high_priority.append(plant)
            attention_today.append(plant)
        elif priority == "Due Today":
            attention_today.append(plant)
        elif priority == "Medium":
            medium_priority.append(plant)

    print("\nHigh Priority:", [p["species"] for p in high_priority])
    print("Medium Priority:", [p["species"] for p in medium_priority])

    while True:
        print("\n1. Water a Plant")
        print("2. Water by Species")
        print("3. Generate Daily Plan")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            plant_id = int(input("Enter Plant ID: "))
            water_plant(plants, plant_id, current_day)

        elif choice == "2":
            species = input("Enter Species: ")
            water_by_species(plants, species, current_day)

        elif choice == "3":
            generate_daily_plan(plants, attention_today)

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
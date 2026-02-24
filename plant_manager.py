def load_plants():
    plants = []
    try:
        with open("initial_stock.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                plant = {
                    "plant_id": int(data[0]),
                    "species": data[1],
                    "water_interval": int(data[2]),
                    "last_watered_day": int(data[3])
                }
                plants.append(plant)
    except FileNotFoundError:
        print("initial_stock.txt not found.")
        choice = input("Create new file? (y/n): ")
        if choice.lower() == "y":
            open("initial_stock.txt", "w").close()
            print("File created. Restart program.")
        else:
            exit()

    return plants


def water_plant(plants, plant_id, current_day):
    for plant in plants:
        if plant["plant_id"] == plant_id:
            plant["last_watered_day"] = current_day
            print("Plant watered successfully.")
            return
    print("Plant ID not found.")


def water_by_species(plants, species, current_day):
    found = False
    for plant in plants:
        if plant["species"].lower() == species.lower():
            plant["last_watered_day"] = current_day
            found = True

    if found:
        print("All plants watered.")
    else:
        print("Species not found.")


def generate_daily_plan(plants, attention_list):
    with open("daily_care_plan.txt", "w") as file:
        file.write("Plants needing attention today:\n")
        for plant in attention_list:
            file.write(f"{plant['plant_id']} - {plant['species']}\n")

    print("daily_care_plan.txt created.")
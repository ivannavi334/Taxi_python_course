from scripts.race import Race

if __name__ == "__main__":
    cars = {
        "Alice": "🚗",
        "Bob": "🚕",
        "Charlie": "🚙",
        "David": "🚓"
    }
    race = Race(cars)
    race.run(time_delay=0.5)
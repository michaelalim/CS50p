def main():
    spacecrafts = [
        {
            "name" : "Voyager 1",
            "distance" : 163
        },
        {
            "name" : "James Webb Space Telescope",
            "distance" : .01
        }
    ]

    # Two ways of updating the dictionary, dictionary name[index if its a list][key] = value
    spacecrafts[0]["orbit"] = "Moon"

    # dictionary name[index if its a list].update({key : value})
    spacecrafts[1].update({"orbit" : "Sun"})

    report(spacecrafts)

def report(spacecrafts):
    for spacecraft in spacecrafts:
        # Note the .get method is using parentheses instead of braces
        # This will result to Distance: unknown, if there is no distance on the dictionary
        print(f"""
        ================== REPORT ==================

        Name: {spacecraft.get("name", "Unknown")}
        Distance: {spacecraft.get("distance", "Unknown")} AU
        Orbit: {spacecraft.get("orbit", "Unknown")}

        ============================================
        """)

main()

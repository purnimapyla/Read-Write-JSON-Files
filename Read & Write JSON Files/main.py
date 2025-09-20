import json
import os

if not os.path.exists("data.json"):
    sample_data = {
        "name": "Purnima",
        "age": 22,
        "city": "Hyderabad"
    }
    with open("data.json", "w") as f:
        json.dump(sample_data, f, indent=4)
    print("Sample data.json file created!")

# Read JSON file
with open("data.json", "r") as f:
    data = json.load(f)
    print("Original Data:")
    print(data)

# Modify data (example: add a new key)
data["status"] = "processed"

# Write to a new JSON file
with open("updated_data.json", "w") as f:
    json.dump(data, f, indent=4)

print("\nUpdated JSON saved!")

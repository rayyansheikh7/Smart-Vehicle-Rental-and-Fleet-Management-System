
import json
import os


class Storage:
    def __init__(self):
        os.makedirs("data", exist_ok=True)

    def save_data(self, filename, data):
        with open(f"data/{filename}.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self, filename):
        path = f"data/{filename}.json"

        if not os.path.exists(path):
            return []

        with open(path, "r") as file:
            return json.load(file)

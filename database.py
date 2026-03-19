# database.py
# -----------
# Loads and saves all data to a JSON file.
#
# The JSON file looks like this:
#
#   {
#     "players": {
#       "Virat Kohli": { "name": "Virat Kohli", "age": 35, "role": "Batsman", ... }
#     },
#     "matches": [
#       { "player": "Virat Kohli", "runs": 82, "balls": 61, "type": "T20", ... }
#     ]
#   }

import json
import os

from config import DATA_FILE


def load_data():
    # Read the JSON file and return the data.
    # If the file doesn't exist yet, return an empty starting structure.
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {"players": {}, "matches": []}


def save_data(data):
    # Write the current data back to the JSON file.
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)


def get_player_matches(data, player_name):
    # Return only the matches that belong to a specific player.
    return [m for m in data["matches"] if m["player"] == player_name]

import json

def load_station_master():
    with open("data/station_master.json", "r") as f:
        return json.load(f)

if __name__ == "__main__":
    station_master = load_station_master()
    print("Station master loaded successfully")

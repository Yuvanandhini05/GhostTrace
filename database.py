import json
import os

DB_FILE = "devices.json"


def load_known_devices():
    
    if not os.path.exists(DB_FILE):
        return []

    with open(DB_FILE, "r") as file:
        return json.load(file)


def save_known_devices(devices):

    with open(DB_FILE, "w") as file:
        json.dump(devices, file, indent=4)


def check_new_devices(current_devices):

    known_devices = load_known_devices()

    known_macs = [device["mac"] for device in known_devices]

    new_devices = []

    for device in current_devices:
        if device["mac"] not in known_macs:
            new_devices.append(device)

    save_known_devices(current_devices)

    return new_devices

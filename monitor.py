import time
from scanner import scan_network, show_devices, detect_intruders

ip_range = "192.168.1.1/24"

print("GhostTrace Live Monitoring Started...")
print("Press CTRL + C to stop.\n")

while True:

    devices = scan_network(ip_range)

    show_devices(devices)

    detect_intruders(devices)

    print("\nNext scan in 10 seconds...")
    print("="*50)

    time.sleep(10)

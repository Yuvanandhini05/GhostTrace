from scapy.all import ARP, Ether, srp
import socket
from fingerprint import get_device_brand, get_threat_level
from database import check_new_devices


# Scan network and collect device information
def scan_network(ip_range):

    print("\n[GhostTrace] Scanning network...\n")

    # Create ARP request packet
    arp = ARP(pdst=ip_range)

    # Create Ethernet broadcast packet
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")

    # Combine packets
    packet = ether / arp

    # Send packet and receive responses
    result = srp(packet, timeout=3, verbose=0)[0]

    devices = []

    for sent, received in result:

        device = {}

        # IP Address
        device["ip"] = received.psrc

        # MAC Address
        device["mac"] = received.hwsrc

        # Hostname detection
        try:
            device["hostname"] = socket.gethostbyaddr(received.psrc)[0]
        except:
            device["hostname"] = "Unknown"

        # Device Brand detection
        device["brand"] = get_device_brand(device["mac"])

        # Threat Level detection
        device["threat"] = get_threat_level(device["brand"])

        devices.append(device)

    return devices


# Display devices in terminal
def show_devices(devices):

    print("IP Address\tMAC Address\t\tBrand\t\t\tThreat Level\tDevice Name")
    print("-" * 100)

    for device in devices:

        print(f"{device['ip']}\t{device['mac']}\t{device['brand']}\t{device['threat']}\t{device['hostname']}")


# Detect new devices (Intruder detection)
def detect_intruders(devices):

    new_devices = check_new_devices(devices)

    if len(new_devices) > 0:

        print("\nALERT! NEW DEVICE DETECTED!\n")

        for device in new_devices:

            print(f"Intruder IP: {device['ip']}")
            print(f"MAC Address: {device['mac']}")
            print(f"Brand: {device['brand']}")
            print(f"Threat Level: {device['threat']}")
            print("-" * 50)

    else:
        print("\nNo new devices detected.")


# Main function
if __name__ == "__main__":

    ip_range = "192.168.1.1/24"

    devices = scan_network(ip_range)

    show_devices(devices)

    detect_intruders(devices)

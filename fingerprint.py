def get_device_brand(mac):
    
    mac_prefix = mac.upper()[0:8]

    brands = {
        "1C:FD:08": "Router (TP-Link)",
        "E0:D5:5E": "Samsung Device",
        "00:50:83": "Intel Device",
        "00:21:0E": "Router / Network Device",
        "FC:FB:FB": "Apple Device",
        "3C:5A:B4": "Google Device",
        "BC:92:6B": "Xiaomi Device",
        "DC:A6:32": "Samsung Phone",
        "F4:F5:E8": "iPhone",
    }

    return brands.get(mac_prefix, "Unknown Device")


def get_threat_level(brand):

    if brand == "Unknown Device":
        return "HIGH RISK"

    elif "Router" in brand:
        return "SAFE"

    elif "Intel" in brand:
        return "SAFE"

    else:
        return "SUSPICIOUS"

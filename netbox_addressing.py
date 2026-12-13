
import os
import requests

NETBOX_URL = os.getenv("NETBOX_URL", "http://netbox:8080/api/")
NETBOX_TOKEN = os.getenv("NETBOX_TOKEN")

if not NETBOX_TOKEN:
    raise ValueError("NetBox API token is missing!")

session = requests.Session()
session.headers.update({
    "Authorization": f"Token {NETBOX_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
})


def get_object(endpoint, params):
    response = session.get(
        NETBOX_URL + endpoint,
        params=params
    )
    response.raise_for_status()
    results = response.json()["results"]

    return results[0] if results else None


def create_prefix():
    prefix = "192.168.10.0/24"

    existing = get_object(
        "ipam/prefixes/",
        {"prefix": prefix}
    )

    if existing:
        print(f"Prefix already exists: {prefix}")
        return existing["id"]

    response = session.post(
        NETBOX_URL + "ipam/prefixes/",
        json={
            "prefix": prefix,
            "status": "active",
            "description": "Cameroon Network Lab LAN"
        }
    )
    response.raise_for_status()

    print(f"Created network prefix: {prefix}")
    return response.json()["id"]


def assign_ip(device_name, interface_name, address):
    device = get_object(
        "dcim/devices/",
        {"name": device_name}
    )

    if not device:
        raise ValueError(f"Device not found: {device_name}")

    interface = get_object(
        "dcim/interfaces/",
        {
            "device_id": device["id"],
            "name": interface_name
        }
    )

    if not interface:
        raise ValueError(f"Interface not found: {interface_name}")

    existing = get_object(
        "ipam/ip-addresses/",
        {"address": address}
    )

    if existing:
        print(f"IP address already exists: {address}")
        return

    response = session.post(
        NETBOX_URL + "ipam/ip-addresses/",
        json={
            "address": address,
            "status": "active",
            "assigned_object_type": "dcim.interface",
            "assigned_object_id": interface["id"],
            "description": f"IP for {device_name}"
        }
    )
    response.raise_for_status()

    print(f"Assigned {address} to {device_name} - {interface_name}")


def main():
    print("Starting IP address automation...")

    create_prefix()

    assign_ip(
        "CAM-ROUTER-01",
        "GigabitEthernet0/0",
        "192.168.10.1/24"
    )

    assign_ip(
        "CAM-SWITCH-01",
        "GigabitEthernet0/1",
        "192.168.10.2/24"
    )

    print("\nIP address automation completed successfully!")


if __name__ == "__main__":
    main()

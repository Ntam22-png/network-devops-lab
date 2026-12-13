
import os
import requests

# NetBox API configuration
NETBOX_URL = os.getenv(
    "NETBOX_URL",
    "http://netbox:8080/api/"
)

NETBOX_TOKEN = os.getenv("NETBOX_TOKEN")

if not NETBOX_TOKEN:
    raise ValueError("NetBox API token is missing!")

HEADERS = {
    "Authorization": f"Token {NETBOX_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

session = requests.Session()
session.headers.update(HEADERS)


def check_connection():
    print("Connecting to NetBox API...")

    response = session.get(
        NETBOX_URL + "dcim/sites/",
        timeout=15
    )

    response.raise_for_status()

    print("Successfully authenticated with NetBox!")


def create_object(endpoint, payload, lookup):
    url = NETBOX_URL + endpoint

    response = session.get(
        url,
        params=lookup,
        timeout=15
    )
    response.raise_for_status()

    results = response.json()["results"]

    if results:
        print(f"Already exists: {payload}")
        return results[0]["id"]

    response = session.post(
        url,
        json=payload,
        timeout=15
    )

    response.raise_for_status()

    result = response.json()

    print(f"Successfully created: {payload}")

    return result["id"]


def provision_network():

    check_connection()

    # Create manufacturer
    manufacturer = create_object(
        "dcim/manufacturers/",
        {
            "name": "Cisco",
            "slug": "cisco"
        },
        {"slug": "cisco"}
    )

    # Create device roles
    router_role = create_object(
        "dcim/device-roles/",
        {
            "name": "Router",
            "slug": "router"
        },
        {"slug": "router"}
    )

    switch_role = create_object(
        "dcim/device-roles/",
        {
            "name": "Switch",
            "slug": "switch"
        },
        {"slug": "switch"}
    )

    # Create device types
    router_type = create_object(
        "dcim/device-types/",
        {
            "manufacturer": manufacturer,
            "model": "Cisco ISR 4331",
            "slug": "cisco-isr-4331"
        },
        {"slug": "cisco-isr-4331"}
    )

    switch_type = create_object(
        "dcim/device-types/",
        {
            "manufacturer": manufacturer,
            "model": "Cisco Catalyst 2960",
            "slug": "cisco-catalyst-2960"
        },
        {"slug": "cisco-catalyst-2960"}
    )

    # Create site
    site = create_object(
        "dcim/sites/",
        {
            "name": "Cameroon Network Lab",
            "slug": "cameroon-network-lab"
        },
        {"slug": "cameroon-network-lab"}
    )

    # Register mock network devices
    devices = [
        {
            "name": "CAM-ROUTER-01",
            "device_type": router_type,
            "device_role": router_role,
            "site": site,
            "status": "active"
        },
        {
            "name": "CAM-SWITCH-01",
            "device_type": switch_type,
            "device_role": switch_role,
            "site": site,
            "status": "active"
        }
    ]

    for device in devices:

        response = session.get(
            NETBOX_URL + "dcim/devices/",
            params={"name": device["name"]},
            timeout=15
        )
        response.raise_for_status()

        if response.json()["results"]:
            print(f"Device already exists: {device['name']}")
            continue

        response = session.post(
            NETBOX_URL + "dcim/devices/",
            json=device,
            timeout=15
        )

        response.raise_for_status()

        print(f"Device provisioned: {device['name']}")

    print("\nNetwork infrastructure provisioning completed!")


if __name__ == "__main__":
    provision_network()

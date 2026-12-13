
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


def get_device(name):
    response = session.get(
        NETBOX_URL + "dcim/devices/",
        params={"name": name}
    )
    response.raise_for_status()
    results = response.json()["results"]

    if not results:
        raise ValueError(f"Device not found: {name}")

    return results[0]["id"]


def create_interface(device_id, name):
    endpoint = NETBOX_URL + "dcim/interfaces/"

    lookup = session.get(
        endpoint,
        params={"device_id": device_id, "name": name}
    )
    lookup.raise_for_status()

    if lookup.json()["results"]:
        print(f"Interface already exists: {name}")
        return

    response = session.post(endpoint, json={
        "device": device_id,
        "name": name,
        "type": "1000base-t",
        "enabled": True
    })
    response.raise_for_status()

    print(f"Interface created: {name}")


def main():
    print("Connecting to NetBox...")

    router_id = get_device("CAM-ROUTER-01")
    switch_id = get_device("CAM-SWITCH-01")

    create_interface(router_id, "GigabitEthernet0/0")
    create_interface(switch_id, "GigabitEthernet0/1")

    print("Network interface automation completed!")


if __name__ == "__main__":
    main()

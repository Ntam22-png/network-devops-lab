
# Network DevOps Lab

A hands-on Network DevOps project demonstrating network infrastructure documentation, IP Address Management (IPAM), Infrastructure as Code concepts, and REST API automation using NetBox and Docker.

## Project Overview

This project builds a simulated network infrastructure environment using Docker Compose and NetBox.

Python scripts communicate with the NetBox REST API to automatically create network devices, interfaces, IP prefixes, and IP address assignments.

The goal is to demonstrate practical skills in network automation, infrastructure management, and API integration.

## Architecture

```mermaid
flowchart TD
    A[Python Automation Scripts] --> B[NetBox REST API]
    B --> C[NetBox Application]
    C --> D[PostgreSQL Database]
    C --> E[Redis]
    F[Grafana] --> G[Monitoring Interface]
```

## Technologies Used

- Docker and Docker Compose
- NetBox
- PostgreSQL
- Redis
- Python
- REST API
- Git and GitHub
- Grafana

## Project Structure

```text
network-devops-lab/
├── docker-compose.yml
├── netbox_init.py
├── netbox_ipam.py
├── netbox_addressing.py
├── .gitignore
└── README.md
```

## Implemented Features

### 1. Infrastructure Deployment
- Deployed NetBox using Docker Compose.
- Configured PostgreSQL as the database.
- Configured Redis for caching and background jobs.
- Deployed Grafana as a monitoring platform.

### 2. Network Device Automation
Used Python and the NetBox REST API to create:

- Cisco manufacturer record
- Router and switch device roles
- Cisco ISR 4331 device type
- Cisco Catalyst 2960 device type
- Cameroon Network Lab site
- CAM-ROUTER-01
- CAM-SWITCH-01

### 3. Interface Automation

Automatically created network interfaces:

- GigabitEthernet0/0
- GigabitEthernet0/1

### 4. IP Address Management

Created the following network:

- Prefix: 192.168.10.0/24
- Router IP: 192.168.10.1/24
- Switch IP: 192.168.10.2/24

These are simulated network inventory records managed through NetBox, not configurations applied to physical Cisco devices.

## Running the Project

### Requirements

- Docker
- Docker Compose
- Python 3
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Ntam22-png/network-devops-lab.git
cd network-devops-lab
```

### 2. Configure environment variables

Create a `.env` file:

```env
DB_PASSWORD=your_database_password
SECRET_KEY=your_secret_key
GRAFANA_PASSWORD=your_grafana_password
NETBOX_TOKEN=your_netbox_api_token
```

Use your own secure values. Never publish your `.env` file or API token.

### 3. Start the containers

```bash
docker compose up -d
```

### 4. Access the applications

- NetBox: http://localhost:8000
- Grafana: http://localhost:3000

### 5. Run the automation scripts

The Python scripts require the `requests` package and access to the NetBox API.

Run them from a Python environment with the required dependencies and environment variables configured:

```bash
python netbox_init.py
python netbox_ipam.py
python netbox_addressing.py
```

## Security

- Environment variables are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- API authentication uses a NetBox API token.
- Never commit passwords, tokens, or secret keys.

## Future Improvements

- Configure Prometheus-based metrics collection.
- Build Grafana monitoring dashboards.
- Expand network device inventory.
- Automate VLAN and subnet documentation.
- Add network configuration validation.
- Improve automation error handling and reporting.

## Author

**Ntam Brandon**

BTech in Computer Networking

GitHub: https://github.com/Ntam22-png



## Project Screenshots

### NetBox Dashboard
![NetBox Dashboard](screenshots/netbox-dashboard.png)

### Network Device Inventory
![Device Inventory](screenshots/netbox-device-inventory.png)

### Device Details
![Device Details](screenshots/netbox-device-details.png)

### Network Interfaces
![Network Interfaces](screenshots/netbox-network-interfaces.png)

### IP Address Management
![IP Address Management](screenshots/netbox-ip-addressing.png)

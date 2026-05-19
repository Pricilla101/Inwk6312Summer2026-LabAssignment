from netmiko import Netmiko

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": "22",
    }
]

loopback_ip = "150.1.1.1 255.255.255.255"


loopback_config = [
   # Interface description
    "interface GigabitEthernet3",
    "description set with Netmiko",
# Loopback interface configuration
    "interface Loopback0",
   f"ip address {loopback_ip}",
    "description Loopback Interface"
]

for device in devices:
    net_connect = Netmiko(**device)
    output = net_connect.send_config_set(loopback_config)
    print(output)


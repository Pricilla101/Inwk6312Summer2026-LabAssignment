from netmiko import Netmiko 

# -------------------------
# Device 192.168.1.101
# -------------------------
device1 = { 
    "device_type": "cisco_ios", 
    "ip": "192.168.1.101",  # Router 1 
    "username": "student", 
    "password": "Meilab123", 
    "secret": "cisco", 
    "port": "22", 
} 

net_connect = Netmiko(**device1) 
print(f"Default prompt: {net_connect.find_prompt()}") 
net_connect.send_command_timing("disable") 
print(f"Disable command: {net_connect.find_prompt()}") 
net_connect.enable() 
print(f"Enable command: {net_connect.find_prompt()}")
net_connect.disconnect()


# -------------------------
# Device 192.168.1.102
# -------------------------
device2 = { 
    "device_type": "cisco_ios", 
    "ip": "192.168.1.102",  # Router 2
    "username": "student", 
    "password": "Meilab123", 
    "secret": "cisco", 
    "port": "22", 
} 

net_connect = Netmiko(**device2) 
print(f"Default prompt: {net_connect.find_prompt()}") 
net_connect.send_command_timing("disable") 
print(f"Disable command: {net_connect.find_prompt()}") 
net_connect.enable() 
print(f"Enable command: {net_connect.find_prompt()}")
net_connect.disconnect()


# -------------------------
# Device 192.168.1.103
# -------------------------
device3 = { 
    "device_type": "cisco_ios", 
    "ip": "192.168.1.103",  # Router 3
    "username": "student", 
    "password": "Meilab123", 
    "secret": "cisco", 
    "port": "22", 
} 

net_connect = Netmiko(**device3) 
print(f"Default prompt: {net_connect.find_prompt()}") 
net_connect.send_command_timing("disable") 
print(f"Disable command: {net_connect.find_prompt()}") 
net_connect.enable() 
print(f"Enable command: {net_connect.find_prompt()}")
net_connect.disconnect()


# -------------------------
# Device 192.168.1.104
# -------------------------
device4 = { 
    "device_type": "cisco_ios", 
    "ip": "192.168.1.104",  # Router 4
    "username": "student", 
    "password": "Meilab123", 
    "secret": "cisco", 
    "port": "22", 
} 

net_connect = Netmiko(**device4) 
print(f"Default prompt: {net_connect.find_prompt()}") 
net_connect.send_command_timing("disable") 
print(f"Disable command: {net_connect.find_prompt()}") 
net_connect.enable() 
print(f"Enable command: {net_connect.find_prompt()}")
net_connect.disconnect()

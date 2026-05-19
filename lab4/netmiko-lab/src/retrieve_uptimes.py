from netmiko import Netmiko 

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": "22"
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": "22"
    }
]

for device in devices:
    net_connect = Netmiko(**device)
    output = net_connect.send_command("show version")
    net_connect.disconnect()

    result = output.find("uptime is")

    if result != -1:
        begin = result
        end = begin + 38
        uptime_text = output[begin:end]
    else:
        uptime_text = "uptime information not found"

    print(device["ip"] + " => " + uptime_text)

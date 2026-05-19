from netmiko import Netmiko

r1 = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
    "port": "22"
    }
r2 ={
    "device_type": "cisco_ios",
    "ip": "192.168.1.102",
    "username": "student",
    "password": "Meilab123",
    "port": "22"
}
r3 ={
    "device_type": "cisco_ios",
    "ip": "192.168.1.103",
    "username": "student",
    "password": "Meilab123",
    "port": "22"
}
r4 ={
    "device_type": "cisco_ios",
    "ip": "192.168.1.104",
    "username": "student",
    "password": "Meilab123",
    "port": "22"
}

for device in (r1, r2, r3, r4):
    net_connect = Netmiko(**device)
    output = net_connect.send_command("show ip interface brief", use_textfsm=True)
    result = net_connect.send_command("show ip route", use_textfsm=True)
    net_connect.disconnect()

   # print(result)

    for interface in result:
        print(interface['protocol'],interface['network'],interface['distance'],interface['metric'])


from netmiko import ConnectHandler
import re

device = {
          "address": "sandbox-iosxr-1.cisco.com",
          "netconf_port": 830,
          "restconf_port": 443,
          "ssh_port": 22,
          "username": "admin",
          "password": "C1sco12345",
          "device_type": "cisco_ios"
          }
#show_interface_config_temp = "show running-config interface{}"
with ConnectHandler(ip = device["address"],
                    port = device["ssh_port"],
                    username = device["username"],
                    password = device["password"],
                    device_type = device["device_type"]) as ch:
    print("------------------")
    print(ch.send_command("show ip interface brief"))
    print(ch.send_command("show arp"))
    print("------------------")

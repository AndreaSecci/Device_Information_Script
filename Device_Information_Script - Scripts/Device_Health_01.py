import platform
import socket
import os
import time
import platform
import socket
import uuid
import subprocess
import psutil
from datetime import timedelta
from ipaddress import ip_address
from IP_MAC_SN import Useful_Codes
from os_version import OS_Version
from platform import architecture
from xml.etree.ElementTree import VERSION
from DISKS import Disk_Information
from Windows_Updates import Windows_Updates

def get_system_info():
    uname = platform.uname()
    hostname = socket.gethostname()
    architecture = platform.architecture()[0]
    os_version = OS_Version.get_windows_version_accurately()
    processor = uname.processor
    ip_address = Useful_Codes.get_ip_address()
    mac = Useful_Codes.get_mac_address()
    serial_number = Useful_Codes.get_serial_number()
    windows_update = Windows_Updates.check_windows_updates()


    boot_time_stamp = psutil.boot_time()
    uptime = timedelta(seconds=int(time.time() - boot_time_stamp))

    print(f"{' ' * 80}")
    print(f"{'='*30} System Information {'='*30}")
    print(f"{' ' * 80}")
    print(f"Device name       :{hostname}")
    print(f"Architecture      :{architecture}")
    print(f"Operating System  :{os_version}")
    print(f"Processor         :{processor}")
    print(f"Serial Number     :{serial_number}")
    print(f"IP Address        :{ip_address}")
    print(f"MAC Address       :{mac}")
    print(f"Uptime            :{uptime}")
    print(f"Updates           :{windows_update}")
    print(f"{' ' * 80}")
    print(f"{'=' * 30} Storage Information {'=' * 30}")
    print(f"{' ' * 80}")
    Disk_Information.print_disk_info()

get_system_info()
input("\nPress Enter to exit...")


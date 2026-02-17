import subprocess
import re
import time

commands = {"BIOS":'sudo dmidecode | grep "BIOS"',
            "BIOS2":"sudo dmidecode -t bios",
            "OS":"uname -a"
           }

bios_info = {"Version":"",
             "Vendor":""
            }

bios_reg_ver = r"Version:\s*([\d]+)"
bios_reg_man =  r"Vendor:\s*(.*?)\."

def show_my_linux_data(commands):
    for key,value in commands.items():
        print(f"{key}, {value}")
    pass

def get_bios_info():
    bios_dump = read_linux_cmd(commands["BIOS2"])
    match = re.search(bios_reg_ver, bios_dump)
    if match:
        bios_info["Version"] = match.group(1)
    match = re.search(bios_reg_man, bios_dump)
    if match:
        bios_info["Vendor"] = match.group(1)
    return bios_info

if __name__ == "__main__":
    show_my_linux_data(commands)
    print(read_linux_cmd(commands["BIOS2"]))
    print(read_linux_cmd(commands["OS"]))

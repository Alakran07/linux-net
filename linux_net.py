#linux_net.py 
#capture network parameters and interface status
#excersice interfaces by turn on and off interfaces and try ping


import subprocess
import re
import time

net_params_cmd = {"IP":"ip -br add",
            "DEF":"ip route",
	    "LINK":"ip link show"
           }
ref_ip = "8.8.8.8"
retrys = "-c5"

int_pattern = r"^(\S+)\s+(\S+)\s+(\S+)?"

network = {
	}

def linux_net_perf(ref_ip,retrys,int_name,pattern):
    #first try ping
    cmd = (f"ping {ref_ip} {retrys}")
    capture_str=read_linux_cmd(cmd)
    print(capture_str)
    #then turn off interface and try ping agin
    cmd = (f"sudo ip link set dev {int_name} down")
    print("Wait for interface to go down")
    capture_str = read_linux_cmd(cmd)
    cmd = (f"ip -br add | grep {int_name}")
    capture_str = read_linux_cmd(cmd)
    print("Now Try Ping")
    cmd = (f"ping {ref_ip} {retrys}")
    capture_str=read_linux_cmd(cmd)
    print(capture_str)
    #then turn on interface again and ping
    cmd = (f"sudo ip link set dev {int_name} up")
    capture_str = read_linux_cmd(cmd)
    print("Wait for interface to go Up")
    cmd = (f"ip -br add | grep {int_name}")
    capture_str = read_linux_cmd(cmd)
    for n in range(0,5):
        match = re.search(r"^(\S+)\s+(\S+)", capture_str)
        print(match.group(2))
        int_status = match.group(2)
        if int_status == "UP":
            print("Interface is up")
            break
        print("Interface is dwon wait a sec to get interface up")
        time.sleep(2)
        capture_str = read_linux_cmd(cmd)
        print(capture_str)

    print("Try ping again, expected to pass")
    for retry in range (0,3):
        cmd = (f"ping {ref_ip} {retrys}")
        capture_str=read_linux_cmd(cmd)
        print(capture_str)
        match = re.search(r"(\d+)%\s+packet loss",capture_str)
        if match.group(1) != "0":
            print("Retry - Ping")
            print(match.group(1).strip())
            time.sleep(.25)
        else:
            print("Ping passed with 100%")
            break
    return

def show_linux_net(network, cmds, pattern):
    #Get links -- ip  -br addr
    ips = read_linux_cmd(cmds["IP"])
    #print(ips)
    matches = re.findall(pattern, ips, re.MULTILINE)
    print(matches)
    for interface, status, ip in matches:
        network[interface]=[status,ip]
    for key, value in network.items():
        print(f"{key}:{value}")
    return network

def read_linux_cmd(cmd):
    sys_info = subprocess.run(cmd, shell = True, capture_output = True, text = True)
    print(f"Executing command: '{cmd}'")
    return f"{sys_info.stdout}\n{sys_info.stderr}".strip()

if __name__ == "__main__":
    network =  show_linux_net(network,net_params_cmd,int_pattern)
    print(network)
    int_name = "enp6s0"
    linux_net_perf(ref_ip,retrys,int_name,int_pattern)

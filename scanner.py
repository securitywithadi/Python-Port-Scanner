"""
The below code is written in Python and helps a user or Analyst to execute Targeted scan on ports mentioned by the user.

Assumptions:
1. The Target is chosen by the user.
2. The ports to be scanned is selected by the user in CSV format as input.
3. The Machine or VM in which the user is going to execute this code has the module "socket" pre-installed.
4. User has consent from the owner to scan the target!

"""

import socket

Target=input("Enter the target to be scanned: ")
print(f"The Target {Target} to be scanned!")

port_inputs=input("Enter the Ports in CSV format without space: ")
ports=[int(p.strip()) for p in port_inputs.split(",")]
print(f"The following ports {ports} on the Target {Target} is going to be scanned!")

for p in ports:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        if s.connect_ex((Target, p)) == 0:
            print(f"Port {p} is open on Target {Target}!")
        else:
            print(f"Port {p} is closed on Target {Target}!")
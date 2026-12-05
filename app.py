import socket

ports = [21, 22, 80, 443]

with open("ips.txt", "r") as file:
    for line in file:
        ip = line.strip()
        if ip:
            for port in ports:
                s = socket.socket()
                s.settimeout(1)
                result = s.connect_ex((ip, port))
                s.close()

                if result == 0:
                    print(f"{ip} open port:{port}")
                else:
                    print(f"{ip} closed port:{port}")
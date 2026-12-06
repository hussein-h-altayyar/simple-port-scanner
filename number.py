import socket

ports = [21, 22, 25, 53, 80, 443, 3306]

target = input("enter your ip: ").strip()

for port in ports:
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex((target, port))
    s.close()

    if result == 0:
        print(f"{target} -> open port -> {port}")
    else:
        print(f"{target} -> is closed in {port}")

print("Scan finished!")
